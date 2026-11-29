#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_doc_13.py
Genera el documento técnico .docx correspondiente al Commit 13 del proyecto Playa Alerta:
Temporizador de Desvanecimiento Automático (5 segundos) para la Tarjeta Informativa Flotante.
"""

import os
import sys

sys.path.append(r"c:\Users\ewara\OneDrive\Escritorio\capetero carpetin\playa-alerta-vs\documentacion_commits")
from generador_base import (
    create_base_doc,
    add_header_banner,
    add_metadata_table,
    add_section_heading,
    add_paragraph_styled,
    add_bullet_styled,
    add_callout,
    add_files_table,
    OUTPUT_DIR
)

def generar_doc_13():
    doc = create_base_doc()
    add_header_banner(
        doc,
        title_text="COMMIT 13: DESVANECIMIENTO AUTOMÁTICO DE TARJETA INFORMATIVA FLOTANTE",
        subtitle_text="Temporizador de 5 segundos con transición suave de opacidad y traslación visual"
    )

    add_metadata_table(doc, {
        "Commit": "Pendiente de registro (Commit 13)",
        "Fecha de Registro": "28 de Noviembre de 2026",
        "Autor / Committer": "ewaradrian <ewaradrian@gmail.com>",
        "Rama": "main",
        "Mensaje de Commit": "feat: desvanecer tarjeta informativa flotante a los 5 segundos con animacion suave",
        "Tipo de Cambio": "Microinteracción Visual, Animación y Optimización de Pantalla"
    })

    add_section_heading(doc, "1. Resumen Ejecutivo")
    add_paragraph_styled(
        doc,
        "Este cambio añade una animación de salida con temporizador automático para la tarjeta informativa institucional "
        "('Tu ciudad, más segura / Consulta y comparte reportes viales en Playa del Carmen'). La tarjeta permanece visible "
        "durante los primeros 5 segundos de carga de la aplicación para orientar al ciudadano, tras los cuales se aplica una "
        "transición CSS progresiva de desvanecimiento (fade-out) y desplazamiento sutil hacia arriba (translateY), "
        "liberando el área del mapa para una navegación limpia y sin obstáculos visuales.",
        bold_prefix="Propósito:"
    )

    add_section_heading(doc, "2. Detalles de Implementación")
    add_paragraph_styled(
        doc,
        "Se implementó el ciclo de vida del elemento mediante JavaScript y CSS:",
        bold_prefix="Mecanismo:"
    )
    add_bullet_styled(
        doc,
        "public/index.html: Identificación unívoca del contenedor flotante mediante id='infoBannerCiudad' con clases de transición fluida.",
        bold_prefix="Identificación DOM:"
    )
    add_bullet_styled(
        doc,
        "public/map.js: Creación del método privado _iniciarTemporizadorBannerInfo() en UIController. Al transcurrir 5000 ms, "
        "aplica opacidad 0, traslación vertical de -14px y desactiva eventos táctiles; al concluir la transición de 800 ms, "
        "remueve de forma segura el nodo del DOM.",
        bold_prefix="Temporizador Programado:"
    )

    add_section_heading(doc, "3. Archivos del Proyecto Impactados")
    archivos = [
        ["public/index.html", "Modificado", "+5 / -4 líneas", "Asignación de id='infoBannerCiudad' y clases de animación duration-700."],
        ["public/map.js", "Modificado", "+23 líneas", "Método _iniciarTemporizadorBannerInfo() con temporizador de 5 segundos y fade-out."],
        ["documentacion_commits/13_Commit_Temporizador_Tarjeta_Informativa.docx", "Nuevo", "Generado", "Documento técnico oficial del cambio."]
    ]
    add_files_table(doc, archivos)

    out_path = os.path.join(OUTPUT_DIR, "13_Commit_Temporizador_Tarjeta_Informativa.docx")
    doc.save(out_path)
    print(f"Generado exitosamente: {out_path}")

if __name__ == "__main__":
    generar_doc_13()
