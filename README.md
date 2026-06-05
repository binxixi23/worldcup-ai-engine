# ⚽ World Cup 2026 Nationwide Autonomous Data Pipeline & Media Engine
### *An Asset-Light, Serverless Travel Logistics & Content Generation Grid*
![System Architecture](./system_architecture.png)
---

## 🇺🇸 English Architecture Breakdown

### 🎯 Project Overview
This project serves as a highly scalable, serverless data pipeline designed to ingest, process, and distribute multilingual travel logistics across all **11 U.S. Host Cities** for the World Cup 2026. By coupling high-tier Large Language Models (LLMs) with automated file-system orchestration, the engine builds a comprehensive tourist survival directory with **$0 active infrastructure overhead**.

### ⚙️ System Architecture & Data Flow
1. **Data Ingestion Matrix:** The Python core processes multi-dimensional venue dictionaries containing raw metadata for Hotels, Restaurants, Attractions, and Souvenir hubs across America.
2. **Cognitive Parsing & Translation:** Deep integration with the **OpenAI GPT-4o API** utilizes strict JSON formatting schemas to evaluate crowd-sourced venue reliability, map day/night safety boundaries, and automatically generate parallel bilingual front-end components.
3. **Payload Pagination Handling:** Designed a block-segmentation chunking routine to automatically slice massive markdown streams into strings under 2,000 characters, bypassing the payload restriction thresholds of the **Notion API**.
4. **Automated Media Synthesis:** Deployed OpenAI's Text-to-Speech framework (`tts-1` Onyx engine) directly into the file stream loop to output pristine, high-energy American English sports-caster narration cuts serialized for faceless short-form video distribution (YouTube Shorts/TikTok).
5. **Time-Sorted Fault Isolation:** Automatically provisions clean, time-stamped directory subfolders (`Guide_Session_DD_MM_YYYY`) per runtime iteration, keeping the software root completely isolated from media storage.

### 🛠️ Local Operational Deployment
To activate this engine on Windows, configure your local environment and execute the serverless batch file:

```cmd
# 1. Install required dependencies
pip install -r requirements.txt

# 2. Configure hidden secure local keys inside a root .env file:
OPENAI_API_KEY=your_secret_key
NOTION_TOKEN=your_notion_integration_token
NOTION_PAGE_ID=your_32_character_page_id

# 3. Trigger via the 1-click Windows Automation Desktop Batch
run_autopilot.bat
```

---
![System Architecture](./architecture.png)
## 🇪🇸 Desglose de la Arquitectura en Español

### 🎯 Descripción General del Proyecto
Este proyecto es un pipeline de datos serverless diseñado para ingerir, procesar y distribuir información logística multilingüe a través de las **11 ciudades anfitrionas de EE. UU.** para el Mundial 2026. Al acoplar Modelos de Lenguaje de Gran Escala (LLM) con orquestación automatizada de archivos, el motor genera un directorio completo de supervivencia turística con **$0 de costos de infraestructura activa**.

### ⚙️ Arquitectura del Sistema y Flujo de Datos
1. **Matriz de Ingesta de Datos:** El núcleo de Python procesa bases de datos multidimensionales que contienen metadatos sin procesar de Hoteles, Restaurantes, Atracciones y Tiendas de Recuerdos en todo el país.
2. **Análisis Cognitivo y Traducción:** La integración profunda con la **API de OpenAI (GPT-4o)** utiliza esquemas estrictos de formato JSON para evaluar la confiabilidad de los lugares basándose en reseñas históricas, delimitar perímetros de seguridad diurnos/nocturnos y generar componentes front-end bilingües paralelos (Inglés/Español).
3. **Paginación de Carga Útil:** Diseñé un algoritmo de segmentación en bloques para fragmentar automáticamente flujos masivos de texto en cadenas de menos de 2,000 caracteres, superando las restricciones de límite de la **API de Notion**.
4. **Síntesis de Medios Automatizada:** Implementa el motor de texto a voz de OpenAI (`tts-1` Onyx) dentro del bucle de ejecución para exportar archivos de audio independientes en inglés americano con tono de comentarista deportivo, optimizados para canales de video automatizados sin rostro (YouTube Shorts/TikTok).
5. **Aislamiento de Archivos por Marca de Tiempo:** Crea automáticamente subcarpetas organizadas por fecha y hora (`Guide_Session_DD_MM_YYYY`) por cada ejecución, manteniendo el directorio raíz del software limpio y libre de archivos multimedia pesados.

### 🛠️ Despliegue Operativo Local
Para activar este motor en Windows, configure sus claves locales y ejecute el archivo por lotes:

```cmd
# 1. Instalar las librerías necesarias
pip install -r requirements.txt

# 2. Configurar las claves seguras dentro de un archivo .env en la raíz:
OPENAI_API_KEY=tu_clave_secreta
NOTION_TOKEN=tu_token_de_notion
NOTION_PAGE_ID=tu_id_de_pagina_de_32_caracteres

# 3. Ejecutar con un solo clic usando el script de automatización de Windows:
run_autopilot.bat
```

---
*Developed as an open-source systems engineering framework for World Cup 2026 logistics orchestration.*
