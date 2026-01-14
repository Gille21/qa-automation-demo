# QA Automation - DemoQA Practice Form

## 📌 Descripción
Este proyecto contiene un conjunto de pruebas automatizadas desarrolladas en **Python + Playwright**
para validar el correcto funcionamiento del formulario de registro de usuarios disponible en:

https://demoqa.com/automation-practice-form

El objetivo es aplicar técnicas de diseño de pruebas de **caja negra** y demostrar buenas prácticas
de automatización QA.

---

## 🧪 Estrategia de Pruebas

Se aplicaron las siguientes técnicas de diseño de pruebas:

### 🔹 Análisis de Valores Límite
- Campo **Mobile Number**:
  - Menos de 10 dígitos (❌)
  - Exactamente 10 dígitos (✅)
- Campo **First Name**:
  - Vacío (❌)
  - Valor válido (✅)

### 🔹 Pruebas Combinatorias
- Combinaciones de:
  - Género (Male, Female, Other)
  - Hobbies (uno o múltiples)

### 🔹 Pruebas Positivas y Negativas
- Registro exitoso
- Envío con datos inválidos
- Validación de campos obligatorios

### 🔹 Elementos Dinámicos
- DatePicker
- Selects dependientes (State / City)

---

## 📂 Estructura del Proyecto
Autom_SBolivar/
│
├── .github/
│   └── workflows/
│       └── playwright.yml         
│
├── pages/
│   └── practice_form_page.py      
│
├── tests/
│   ├── test_happy_path.py         
│   ├── test_negative_cases.py     
│   ├── test_combinations.py       
│   └── test_dynamic_elements.py   
│
├── screenshots/                   
│
├── requirements.txt               
├── conftest.py                    
├── pytest.ini                     
└── README.md                      
---

## 🚀 Tecnologías Utilizadas
- Python 3.10
- Playwright
- Pytest
- Faker
- Page Object Model (POM)

---

## ▶️ Ejecución de Pruebas

### 1. Crear entorno virtual
```bash
    python -m venv venv
    source venv/Scripts/activate
```
### 2. Instalar dependencias
```bash
    pip install -r requirements.txt
    playwright install
```
### 3. Ejecutar tests
```bash
    pytest -v
```