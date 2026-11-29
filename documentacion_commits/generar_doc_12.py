#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_doc_12.py
Genera el documento técnico .docx correspondiente al Commit 12 del proyecto Playa Alerta:
Barra Superior de Filtros de Reportes (Todos / Incidencias / Tráfico),
Marcadores Chip en Mapa y Adaptación Móvil del Panel de Administración con Tarjetas y Paginación.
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

def generar_doc_12():
    doc = create_base_doc()
    add_header_banner(
        doc,
        title_text="COMMIT 12: FILTRO SUPERIOR DE REPORTES Y PANEL ADMINISTRATIVO ESTILO MÓVIL",
        subtitle_text="Pills de filtrado en vivo, marcadores tipo chip en Leaflet y panel de moderación con tarjetas responsivas"
    )

    add_metadata_table(doc, {
        "Commit": "Pendiente de registro (Commit 12)",
        "Fecha de Registro": "28 de Noviembre de 2026",
        "Autor / Committer": "ewaradrian <ewaradrian@gmail.com>",
        "Rama": "main",
        "Mensaje de Commit": "feat: agregar barra superior de filtros en mapa y panel de reportes estilo movil con tarjetas y paginacion",
        "Tipo de Cambio": "Interfaz de Usuario (UI/UX), Filtrado Dinámico y Responsividad Móvil"
    })

    add_section_heading(doc, "1. Resumen Ejecutivo")
    add_paragraph_styled(
        doc,
        "En este commit se implementaron dos mejoras visuales y funcionales clave alineadas con las especificaciones de diseño: "
        "en primer lugar, una barra superior de filtros ('Todos', 'Incidencias', 'Tráfico') flotante sobre el mapa que permite filtrar "
        "de forma reactiva los marcadores visibles sin recargar la página. En segundo lugar, se renovó integralmente el Panel de "
        "Administración para adoptar una vista móvil basada en tarjetas ('cards') estilizadas, que incluye información detallada del reporte "
        "(#ID, categoría, estado con indicador visual, título y ubicación), botones de acción directa ('Ver mapa' y 'Eliminar'), "
        "buscador en tiempo real y paginación fluida (3 reportes por página) con pie informativo institucional.",
        bold_prefix="Alcance del Cambio:"
    )

    add_section_heading(doc, "2. Componentes Técnicos Desarrollados")
    add_paragraph_styled(
        doc,
        "La implementación involucra la coordinación de capas HTML semánticas, estilos CSS modernos y controladores OOP en JavaScript:",
        bold_prefix="Arquitectura de la Solución:"
    )
    add_bullet_styled(
        doc,
        "Barra Superior de Filtros (filtroBar): Ubicada en la parte superior central de la interfaz con efecto backdrop-blur y píldoras interactivas. "
        "Al seleccionar un filtro, actualiza el estado activo y notifica a MapController para mostrar/ocultar los marcadores correspondientes.",
        bold_prefix="Filtros en Vivo:"
    )
    add_bullet_styled(
        doc,
        "Marcadores Tipo Chip en Leaflet: Se rediseñaron los puntos de reporte en el mapa como 'pills' flotantes con borde cromático e ícono "
        "específico (▲ Incidencia · Activo, ↔ Tráfico · Activo, ✓ Resuelto) facilitando su identificación directa a simple vista.",
        bold_prefix="Diseño de Marcadores en Mapa:"
    )
    add_bullet_styled(
        doc,
        "Panel de Administración Estilo Móvil: Reemplazo de la tabla clásica por una lista reactiva de tarjetas redondeadas con jerarquía visual: "
        "etiqueta superior con ID formateado (#024), toggle rápido de estado activo/resuelto, título principal, descripción/coordenadas y botones simétricos.",
        bold_prefix="Vista de Tarjetas:"
    )
    add_bullet_styled(
        doc,
        "Paginación y Navegación: Sistema de paginación integrado que computa páginas según el número de reportes filtrados, permitiendo navegar "
        "con 'Siguiente →' y '← Anterior', además del enlace rápido '← Volver al mapa' para regresar a la vista interactiva.",
        bold_prefix="Experiencia de Usuario:"
    )

    add_section_heading(doc, "3. Archivos del Proyecto Impactados")
    archivos = [
        ["public/index.html", "Modificado", "+85 / -60 líneas", "Estructura de la barra de filtros superior, tarjeta informativa y contenedor de tarjetas móviles del panel."],
        ["public/styles.css", "Modificado", "+75 líneas", "Estilos para .filtro-btn, marcadores flotantes .report-chip-marker y contenedor responsivo de tarjetas."],
        ["public/map.js", "Modificado", "+180 / -120 líneas", "Lógica de filtrado de marcadores, renderizado de tarjetas móviles, paginación y actualización de chips."],
        ["documentacion_commits/12_Commit_Filtro_Superior_y_Panel_Movil.docx", "Nuevo", "Generado", "Documentación técnica oficial del cambio."]
    ]
    add_files_table(doc, archivos)

    add_section_heading(doc, "4. Criterios de Aceptación y Validación")
    add_bullet_styled(doc, "Validación de sintaxis de JavaScript exitosa sin errores (`node -c public/map.js`).", bold_prefix="Chequeo de Código:")
    add_bullet_styled(doc, "Al pulsar 'Incidencias' o 'Tráfico' en la barra superior, el mapa solo muestra los marcadores del tipo seleccionado.", bold_prefix="Filtrado en Mapa:")
    add_bullet_styled(doc, "Al pulsar 'Acceso Admin' e ingresar 'VIALIDADES', se abre el panel móvil con el diseño idéntico a la referencia.", bold_prefix="Panel Administrativo:")
    add_bullet_styled(doc, "La paginación avanza de 3 en 3 reportes y calcula correctamente el rango (ej. '1–3 de 23 reportes').", bold_prefix="Paginación:")
    add_bullet_styled(doc, "El botón 'Ver mapa' centra y vuela el mapa suavemente hasta la ubicación del reporte seleccionado.", bold_prefix="Geonavegación:")

    out_path = os.path.join(OUTPUT_DIR, "12_Commit_Filtro_Superior_y_Panel_Movil.docx")
    doc.save(out_path)
    print(f"Generado exitosamente: {out_path}")

if __name__ == "__main__":
    generar_doc_12()
