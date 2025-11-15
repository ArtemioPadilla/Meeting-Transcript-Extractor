#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from bs4 import BeautifulSoup
import json
import csv
import re
import sys

def detect_format(soup):
    """
    Detecta automáticamente el formato del HTML (tldv.io o fireflies.ai)
    """
    # Verificar si es formato tldv.io
    if soup.find('p', {'data-index': True}):
        tldv_speaker = soup.find('span', {'data-speaker': 'true'})
        if tldv_speaker:
            return 'tldv'

    # Verificar si es formato fireflies.ai
    if soup.find('div', class_='paragraph-root'):
        return 'fireflies'

    return 'unknown'

def extract_conversation_from_tldv(html_content):
    """
    Extrae la conversación de elementos HTML de tldv.io
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    conversation = []
    
    # Buscar todos los elementos p con data-index
    conversation_blocks = soup.find_all('p', {'data-index': True})
    
    for block in conversation_blocks:
        # Extraer información del hablante
        speaker_span = block.find('span', {'data-speaker': 'true'})
        if speaker_span:
            # Buscar el span interno que contiene el nombre (no el timestamp ni el ":")
            name_spans = speaker_span.find_all('span')
            speaker_name = "Desconocido"
            for span in name_spans:
                # Evitar el span con class="hidden" que contiene ":"
                if not span.get('class') or 'hidden' not in span.get('class', []):
                    text = span.get_text().strip()
                    # Evitar timestamps (formato MM:SS)
                    if text and not re.match(r'^\d{2}:\d{2}$', text):
                        speaker_name = text
                        break
        else:
            speaker_name = "Desconocido"
        
        # Extraer el tiempo inicial
        time_ms = int(block.get('data-time', 0))
        time_formatted = format_time_from_ms(time_ms)
        
        # Extraer el texto de la conversación
        text_spans = block.find_all('span', {'data-speaker': 'false'})
        text_parts = []
        
        for span in text_spans:
            text_parts.append(span.get_text().strip())
        
        full_text = ' '.join(text_parts).strip()
        
        # Crear el diccionario con la información
        conversation_entry = {
            'index': int(block.get('data-index', 0)),
            'speaker': speaker_name,
            'text': full_text,
            'time_ms': time_ms,
            'time_formatted': time_formatted,
            'timestamp_url': extract_timestamp_url(block)
        }
        
        conversation.append(conversation_entry)
    
    return conversation

def extract_conversation_from_fireflies(html_content):
    """
    Extrae la conversación de elementos HTML de fireflies.ai
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    conversation = []

    # Buscar todos los elementos div con clase paragraph-root
    conversation_blocks = soup.find_all('div', class_='paragraph-root')

    for index, block in enumerate(conversation_blocks):
        # Extraer el nombre del hablante
        speaker_element = block.find('span', class_='name')
        if speaker_element:
            speaker_name = speaker_element.get_text().strip()
        else:
            speaker_name = "Desconocido"

        # Extraer el texto de la conversación
        text_element = block.find('span', {'id': re.compile(r'^\d+-transcript-sentence$')})
        if text_element:
            full_text = text_element.get_text().strip().replace('\xa0', ' ')
        else:
            full_text = ""

        # Extraer el tiempo desde la clase CSS (formato: cap-time-0.56--1.36)
        time_ms = 0
        time_formatted = "00:00"

        if text_element:
            class_list = text_element.get('class', [])
            for class_name in class_list:
                if 'cap-time-' in class_name:
                    # Extraer el tiempo usando regex (formato: cap-time-START--END)
                    match = re.search(r'cap-time-([\d.]+)--([\d.]+)', class_name)
                    if match:
                        start_time_seconds = float(match.group(1))
                        time_ms = int(start_time_seconds * 1000)
                        time_formatted = format_time_from_ms(time_ms)
                    break

        # Buscar URL de timestamp (si existe)
        timestamp_url = None
        link_button = block.find('div', class_='link-button')
        if link_button:
            # fireflies.ai usa botones en lugar de enlaces directos
            # La URL no está directamente accesible en el HTML estático
            timestamp_url = None

        # Crear el diccionario con la información
        conversation_entry = {
            'index': index,
            'speaker': speaker_name,
            'text': full_text,
            'time_ms': time_ms,
            'time_formatted': time_formatted,
            'timestamp_url': timestamp_url
        }

        conversation.append(conversation_entry)

    return conversation

def extract_conversation_from_html(html_content):
    """
    Extrae la conversación detectando automáticamente el formato
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    format_type = detect_format(soup)

    if format_type == 'tldv':
        return extract_conversation_from_tldv(html_content)
    elif format_type == 'fireflies':
        return extract_conversation_from_fireflies(html_content)
    else:
        print(f"⚠️  Advertencia: Formato de HTML desconocido")
        return []

def format_time_from_ms(milliseconds):
    """
    Convierte milisegundos a formato MM:SS o HH:MM:SS
    """
    seconds = milliseconds / 1000
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    else:
        return f"{minutes:02d}:{seconds:02d}"

def extract_timestamp_url(block):
    """
    Extrae la URL del timestamp si existe
    """
    link = block.find('a')
    if link and link.get('href'):
        return link.get('href')
    return None

def save_conversation_to_file(conversation, filename='conversacion.txt', format_type='text'):
    """
    Guarda la conversación en un archivo
    """
    if format_type == 'text':
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=== TRANSCRIPCIÓN DE CONVERSACIÓN ===\n\n")
            for entry in conversation:
                f.write(f"[{entry['time_formatted']}] {entry['speaker']}: {entry['text']}\n")
    
    elif format_type == 'csv':
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Índice', 'Hablante', 'Texto', 'Tiempo (ms)', 'Tiempo Formateado', 'URL'])
            for entry in conversation:
                writer.writerow([
                    entry['index'], 
                    entry['speaker'], 
                    entry['text'], 
                    entry['time_ms'], 
                    entry['time_formatted'],
                    entry['timestamp_url'] or ''
                ])
    
    elif format_type == 'json':
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(conversation, f, ensure_ascii=False, indent=2)

def print_conversation(conversation):
    """
    Imprime la conversación de forma legible
    """
    print("=== CONVERSACIÓN EXTRAÍDA ===\n")
    for entry in conversation:
        print(f"[{entry['time_formatted']}] {entry['speaker']}: {entry['text']}")
    print(f"\nTotal de intervenciones: {len(conversation)}")

def process_html_file(file_path):
    """
    Procesa un archivo HTML completo y retorna la conversación y el formato detectado
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # Detectar el formato
        soup = BeautifulSoup(html_content, 'html.parser')
        format_type = detect_format(soup)

        # Extraer la conversación
        conversation = extract_conversation_from_html(html_content)
        return conversation, format_type

    except FileNotFoundError:
        print(f"❌ Error: No se pudo encontrar el archivo {file_path}")
        print("   Asegúrate de que el archivo existe en el directorio actual")
        return [], 'unknown'
    except Exception as e:
        print(f"❌ Error al procesar el archivo: {e}")
        return [], 'unknown'

# EJECUCIÓN PRINCIPAL
if __name__ == "__main__":
    print("🚀 Iniciando extractor de conversaciones...\n")

    # Obtener el nombre del archivo desde los argumentos de línea de comandos
    # Si no se proporciona, usar 'div.html' por defecto
    if len(sys.argv) > 1:
        html_file = sys.argv[1]
    else:
        html_file = 'div.html'

    # Procesar el archivo HTML
    print(f"📂 Procesando archivo {html_file}...")
    conversation, detected_format = process_html_file(html_file)

    # Mostrar el formato detectado
    format_names = {
        'tldv': 'tldv.io',
        'fireflies': 'fireflies.ai',
        'unknown': 'desconocido'
    }
    format_display = format_names.get(detected_format, 'desconocido')
    print(f"🔍 Formato detectado: {format_display}\n")

    if conversation:
        print(f"✅ Se encontraron {len(conversation)} intervenciones\n")
        
        # Mostrar los resultados en pantalla
        print_conversation(conversation)
        
        print("\n" + "="*50)
        print("💾 Guardando archivos...")
        
        # Guardar en diferentes formatos
        save_conversation_to_file(conversation, 'conversacion.txt', 'text')
        save_conversation_to_file(conversation, 'conversacion.csv', 'csv')
        save_conversation_to_file(conversation, 'conversacion.json', 'json')
        
        print("✅ Archivos guardados exitosamente:")
        print("   📄 conversacion.txt (formato texto)")
        print("   📊 conversacion.csv (formato CSV)")
        print("   🗂️  conversacion.json (formato JSON)")
        
        # Mostrar estadísticas
        speakers = set(entry['speaker'] for entry in conversation)
        print(f"\n📈 Estadísticas:")
        print(f"   👥 Participantes: {len(speakers)}")
        print(f"   💬 Total intervenciones: {len(conversation)}")
        
        if conversation:
            duration_ms = conversation[-1]['time_ms'] - conversation[0]['time_ms']
            duration_formatted = format_time_from_ms(duration_ms)
            print(f"   ⏱️  Duración aproximada: {duration_formatted}")
            
    else:
        print("❌ No se pudo procesar el archivo o no se encontraron conversaciones.")
        print("\nPosibles causas:")
        print(f"   • El archivo {html_file} no existe")
        print("   • El archivo no contiene elementos con la estructura esperada")
        print("   • Problema de codificación del archivo")
        print("   • Formato HTML no soportado (sólo tldv.io y fireflies.ai)")

    print("\n🎉 Proceso completado!")