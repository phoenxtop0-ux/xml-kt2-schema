import sys
from pathlib import Path

from lxml import etree


def main():
    folder = Path(__file__).resolve().parent
    xml_path = Path(sys.argv[1]) if len(sys.argv) > 1 else folder / "notebook.xml"
    parser = etree.XMLParser(resolve_entities=False, no_network=True)

    try:
        document = etree.parse(str(xml_path), parser)
    except etree.XMLSyntaxError as error:
        print("XML well-formed: нет")
        print(error)
        return 1
    except OSError as error:
        print(f"Не удалось открыть XML: {error}")
        return 1

    print("XML well-formed: да")

    try:
        schema_document = etree.parse(str(folder / "notebook.xsd"), parser)
        schema = etree.XMLSchema(schema_document)
    except (OSError, etree.XMLSyntaxError, etree.XMLSchemaParseError) as error:
        print(f"Ошибка загрузки схемы: {error}")
        return 1

    if not schema.validate(document):
        print("XML Schema valid: нет")
        for error in schema.error_log:
            print(f"Строка {error.line}: {error.message}")
        return 1

    print("XML Schema valid: да")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
