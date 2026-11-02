"""РК № 1. Вариант 25-Г. Разделы и документы."""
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
    document_id: int  # Основной документ (один ко многим).


@dataclass
class DocumentSection:
    document_id: int
    section_id: int


documents = [
    Document(1, "Проектный документ"),
    Document(2, "Документ испытаний"),
    Document(3, "Архивная опись"),
]

sections = [
    Section(1, "Анализ рисков", 7, 1),
    Section(2, "План работ", 4, 1),
    Section(3, "Описание тестов", 8, 2),
    Section(4, "Аннотация", 2, 3),
]

# Анализ рисков входит и в проектный документ, и в документ испытаний.
links = [
    DocumentSection(1, 1), DocumentSection(1, 2),
    DocumentSection(2, 1), DocumentSection(2, 3),
    DocumentSection(3, 4),
]


def main():
    doc_by_id = {d.id: d for d in documents}
    section_by_id = {s.id: s for s in sections}

    print("Г1. Документы на букву «А» и их основные разделы")
    for d in documents:
        if d.title.casefold().startswith("а"):
            titles = [s.title for s in sections if s.document_id == d.id]
            print(f"{d.title} — {', '.join(titles)}")

    print("\nГ2. Максимальное число страниц по возрастанию")
    maxima = []
    for d in documents:
        pages = [s.pages for s in sections if s.document_id == d.id]
        if pages:
            maxima.append((d.title, max(pages)))
    for document, pages in sorted(maxima, key=lambda row: row[1]):
        print(f"{document} — {pages}")

    print("\nГ3. Все связи разделов и документов по документам")
    pairs = [
        (doc_by_id[link.document_id].title, section_by_id[link.section_id].title)
        for link in links
    ]
    for document, section in sorted(pairs):
        print(f"{document} — {section}")


if __name__ == "__main__":
    main()
