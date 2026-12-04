# Asistente UNE 157001:2014 (LAMB)

Migración de `cce-ops/asistente-une157001` (HTML/CSS/JS estático) a la plantilla
`lamb-tool-template`: **Python 3.12 + FastAPI + Jinja2 + SQLite + LTI 1.1**.

Herramienta de apoyo para la elaboración formal de los documentos que constituyen
un proyecto técnico, conforme a la norma UNE 157001:2014 (AENOR, junio 2014).

## Funciones (todas las del original)

- **10 pestañas**: Estructura documental, Memoria, Anexos, Planos, Pliego, Mediciones y presupuesto, Normas de consulta, Definiciones, Verificador y Documentación.
- Contenido íntegro de la norma: 7 documentos (4.1), requisitos generales (4.2), información inicial, capítulos 1.1–1.10 de la Memoria, Anexos, normas de representación de Planos, apartados (a)–(e) del Pliego, Mediciones, Presupuesto, normas para consulta y glosario.
- **Generador de encabezado** del proyecto (4.2) con 15 campos y botón Copiar.
- **Verificador de completitud**: porcentaje por bloque y total, elementos pendientes, con progreso persistente por sesión.
- **Lista de control documental** imprimible, también con progreso persistente.
- Aviso de que la herramienta no sustituye a la norma ni a la interpretación profesional.

## Estructura

| Módulo | Contenido |
|--------|-----------|
| `app/tools/une_data.py` | Contenido de la norma (convertido de data.js) |
| `app/tools/une_logic.py` | Verificador, encabezado y datos completos |
| `app/routers/tools.py` | Rutas `/demo/*` y `/tools/*` |

## Puesta en marcha

```bash
cp .env.example .env
set -a; . .env; set +a
uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Prueba sin LMS: `http://localhost:8080/demo/une`.

## Licencia

GPL-3.0 (plantilla LAMB).
