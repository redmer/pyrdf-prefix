import csv
import datetime as dt
import io
import keyword
import sys
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from string import Template
from sys import stderr

import pyoxigraph  # noqa
from pyoxigraph import Literal, NamedNode, RdfFormat, Store

type DescMapping = dict[NamedNode, Literal]

# Fallback formats, used when the Content-Type of a response is too generic to
# derive an RDF syntax from.
CONTENT_TYPE_FORMATS: dict[str, RdfFormat] = {
    "text/turtle": RdfFormat.TURTLE,
    "application/x-turtle": RdfFormat.TURTLE,
    "application/rdf+xml": RdfFormat.RDF_XML,
    "application/xml": RdfFormat.RDF_XML,
    "text/xml": RdfFormat.RDF_XML,
    "application/ld+json": RdfFormat.JSON_LD,
    "application/n-triples": RdfFormat.N_TRIPLES,
    "application/n-quads": RdfFormat.N_QUADS,
    "application/trig": RdfFormat.TRIG,
}


def sniff_format(content_type: str | None) -> RdfFormat | None:
    """Pick an RdfFormat from a Content-Type header, ignoring charset params."""
    if not content_type:
        return None
    media_type = content_type.split(";", 1)[0].strip().lower()
    return CONTENT_TYPE_FORMATS.get(media_type)


@dataclass
class PredefinedClass:
    nsIRI: str  # base namespace, conceptual source
    downloadFormat: RdfFormat | None  # format to parse downloaded file as
    issueWarnings: bool = False  # issue warnings if the local name is unknown
    sourceIRI: str | None = None  # overrides iri, if defined
    hasContainerMembershipProperties: bool = False
    title: str = ""
    fallbackIRIs: tuple[str, ...] = ()  # secondary sources to try if sourceIRI fails
    actualSource: str | None = None  # URL that actually supplied the data


def dedupe_rdf_ids(data: bytes) -> bytes:
    """Drop repeated `rdf:ID` definitions from malformed RDF/XML.

    Some vocabulary files (notably the W3C iCalendar vocabulary) repeat identical
    property definitions, which makes a strict RDF/XML parser fail. Blocks are
    identified by their `rdf:ID`; a later duplicate is dropped wholesale when it
    is identical to the first one, else its children are merged into the first.
    """
    rdf_id = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}ID"
    root = ET.fromstring(data)
    first: dict[str, ET.Element] = {}
    changed = False
    for parent in root.iter():
        for child in list(parent):
            id_value = child.get(rdf_id)
            if id_value is None:
                continue
            original = first.get(id_value)
            if original is None:
                first[id_value] = child
                continue
            changed = True
            if ET.tostring(original) != ET.tostring(child):
                known = {ET.tostring(grandchild) for grandchild in original}
                for grandchild in list(child):
                    if ET.tostring(grandchild) not in known:
                        original.append(grandchild)
            parent.remove(child)
    if not changed:
        return data
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _parse(data: bytes, fmt: RdfFormat, info: PredefinedClass) -> Store:
    store = Store()
    try:
        store.load(io.BytesIO(data), fmt, base_iri=info.nsIRI)
    except SyntaxError:
        if fmt != RdfFormat.RDF_XML:
            raise
        store = Store()
        store.load(io.BytesIO(dedupe_rdf_ids(data)), fmt, base_iri=info.nsIRI)
    return store


def load_from_url(info: PredefinedClass) -> DescMapping:
    if info.downloadFormat is None:
        raise ValueError("Cannot attempt to download file without format")

    # Download and parse the original source file, trying each fallback URL in
    # order until one yields a parseable RDF document.
    candidates = [info.sourceIRI or info.nsIRI, *info.fallbackIRIs]
    last_error: Exception | None = None
    for url in candidates:
        req = urllib.request.Request(url)
        req.add_header("Accept", "*/*")
        req.add_header("User-Agent", "curl/8.7.1")
        try:
            with urllib.request.urlopen(req) as response:
                content_type = response.headers.get("Content-Type")
                data = response.read()
            fmt = sniff_format(content_type) or info.downloadFormat
            store = _parse(data, fmt, info)
        except Exception as err:  # e.g. missing URL, HTTP error, or parse failure
            print(f"Source {url!r} unusable for {info.nsIRI}: {err}", file=stderr)
            last_error = err
            continue
        info.actualSource = url
        break
    else:
        raise RuntimeError(
            f"All sources failed for {info.nsIRI}: {last_error}"
        ) from last_error

    # Get all defined localnames, whether as subject, predicate or object.
    lnames = set()
    filter_subjects = Template("""
        SELECT ?lname WHERE {
            { ?lname ?p ?o . FILTER ( STRSTARTS(str(?lname), "$BASE" ) ) } UNION
            { ?s ?lname ?o . FILTER ( STRSTARTS(str(?lname), "$BASE" ) ) } UNION
            { ?s ?p ?lname . FILTER ( STRSTARTS(str(?lname), "$BASE" ) ) } 
        }
    """).substitute({"BASE": info.nsIRI})

    q = store.query(filter_subjects)  # type: ignore
    q = q  # type: pyoxigraph.QuerySolution
    for row in q:
        lnames.add(row["lname"])

    lname_docstring: DescMapping = dict()

    # Get docstrings of all those lnames
    for lname in lnames:
        get_docstring = Template("""
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX schema: <https://schema.org/>

SELECT DISTINCT ?docstring WHERE {
  {
    $this rdfs:comment|skos:definition ?ds .
  } UNION {
    $this schema:description|skos:note ?ds .
  }

  # The language has to be either EN or have no language tag
  FILTER ( LANGMATCHES(LANG(?ds), "en") || LANG(?ds) = '')

  BIND (?ds AS ?docstring)
}
limit 10

                        """).substitute({"this": lname})
        q = store.query(get_docstring)  # type: ignore
        q = q  # type: pyoxigraph.QuerySolution
        for row in q:
            lname_docstring[lname] = row["docstring"]

    return lname_docstring


def predefined_class_as_string(
    alias: str, contents: DescMapping, info: PredefinedClass
) -> str:
    lnames = ""
    nonPyIdentifiers: list[str] = list()

    for lname in sorted(contents.keys()):
        comment = contents[lname]
        attr = lname.value.removeprefix(info.nsIRI)
        if not len(attr):
            continue  # ignore the `:` subject
        if not attr.isidentifier() or keyword.iskeyword(attr):
            # we can't add this directly, sadly losing docstrings too...
            nonPyIdentifiers.append(attr)
            continue
        docstring = comment.value
        lnames += f'''
    {attr}: NamedNode
    """{docstring}"""'''

    return f'''\
from pyoxigraph import NamedNode

from pyrdf_prefix import PredefinedNamespace

class {alias}(PredefinedNamespace):
    """{info.title}"""
    # Conversion-Date: {dt.datetime.now(dt.UTC).isoformat(timespec="minutes")}
    # Source: {info.actualSource or info.sourceIRI or info.nsIRI}

    _nsBaseIri = "{info.nsIRI}"
    _issueWarning = {info.issueWarnings}
    _withContainerMembershipProperty = {info.hasContainerMembershipProperties}
    _nonPyIdentifiers = {tuple(nonPyIdentifiers)}

    {lnames}
'''


def known_prefixes():
    results: dict[str, PredefinedClass] = dict()
    with open("docs/Predefined-Namespaces.tsv") as tsv:
        reader = csv.DictReader(
            tsv,
            (
                "Prefix",
                "NamespaceIRI",
                "SourceIRI",
                "Title",
                "SourceFormat",
                "ReasonForInclusion",
            ),
            delimiter="\t",
        )
        next(reader)
        for line in reader:
            results[line["Prefix"]] = PredefinedClass(
                line["NamespaceIRI"],
                RdfFormat.from_extension(line["SourceFormat"]),
                issueWarnings=True,
                sourceIRI=line["SourceIRI"],
                hasContainerMembershipProperties=line["Prefix"] == "RDF",
                title=line["Title"],
            )

    return results


if __name__ == "__main__":
    failed = set()
    wanted = set(sys.argv[1:])
    for alias, info in known_prefixes().items():
        if wanted and alias not in wanted:
            continue
        try:
            contents = load_from_url(info)
            result = predefined_class_as_string(alias, contents, info)
            outfn = f"src/pyrdf_prefix/predefined/_{alias}.py"
            with open(outfn, "w") as out:
                print(result, file=out)
            print(f"PredefinedNamespace for '{alias}' DONE: {outfn}")
        except Exception as err:
            print(f"PredefinedNamespace for '{alias}' FAIL:", err, file=stderr)
            failed.add(alias)
            continue

    print(f"FAILED: {', '.join(failed)}")
