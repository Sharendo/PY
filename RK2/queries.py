"""Запросы РК1, вариант 25-Г. Разделы и документы."""
from dataclasses import dataclass


@dataclass
class Document:
    id: int
    title: str


@dataclass
class Section:
    id: int
    title: str
    pages: int
    document_id: int


@dataclass
class DocumentSection:
    document_id: int
    section_id: int


def g1(documents, sections):
    """Документы на букву «А» и названия их основных разделов."""
    return [
        (d.title, [s.title for s in sections if s.document_id == d.id])
        for d in documents if d.title.casefold().startswith("а")
    ]


def g2(documents, sections):
    """Максимальная длина раздела в каждом непустом документе."""
    maxima = []
    for d in documents:
        pages = [s.pages for s in sections if s.document_id == d.id]
        if pages:
            maxima.append((d.title, max(pages)))
    return sorted(maxima, key=lambda row: row[1])


def g3(documents, sections, links):
    """Все пары «документ — раздел» из связи многие ко многим."""
    doc_by_id = {d.id: d.title for d in documents}
    section_by_id = {s.id: s.title for s in sections}
    return sorted(
        (doc_by_id[link.document_id], section_by_id[link.section_id])
        for link in links
    )
