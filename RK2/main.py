from queries import Document, DocumentSection, Section, g1, g2, g3


def main():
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
    links = [
        DocumentSection(1, 1), DocumentSection(1, 2),
        DocumentSection(2, 1), DocumentSection(2, 3),
        DocumentSection(3, 4),
    ]

    print("Г1. Документы на букву «А» и их основные разделы")
    for document, titles in g1(documents, sections):
        print(f"{document} — {', '.join(titles)}")

    print("\nГ2. Максимальное число страниц по возрастанию")
    for document, pages in g2(documents, sections):
        print(f"{document} — {pages}")

    print("\nГ3. Все связи разделов и документов по документам")
    for document, section in g3(documents, sections, links):
        print(f"{document} — {section}")


if __name__ == "__main__":
    main()
