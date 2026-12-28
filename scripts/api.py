import argparse, json, os, subprocess, tempfile
import xml.etree.ElementTree as ET
from html import escape

"""
  Generates the data of the API pages from the public headers of sfizz,
  in a checkout of its repository. Needs Doxygen.
"""
headers = ["sfizz.h", "sfizz_message.h"]
config = """
INPUT                 = src/sfizz.h src/sfizz_message.h
OUTPUT_DIRECTORY      = {}
GENERATE_HTML         = NO
GENERATE_LATEX        = NO
GENERATE_XML          = YES
OPTIMIZE_OUTPUT_FOR_C = YES
JAVADOC_AUTOBRIEF     = YES
FULL_PATH_NAMES       = NO
MACRO_EXPANSION       = YES
EXPAND_ONLY_PREDEF    = YES
PREDEFINED            = SFIZZ_EXPORTED_API= SFIZZ_ANONYMOUS_UNION=
EXCLUDE_SYMBOLS       = SFIZZ_EXPORTED_API SFIZZ_ANONYMOUS_UNION
QUIET                 = YES
WARN_IF_UNDOCUMENTED  = NO
ALIASES               = "true=<b>true</b>" "false=<b>false</b>" "null=<b>NULL</b>"
"""

simple_tags = {
  "bold": "b", "computeroutput": "code", "emphasis": "em",
  "itemizedlist": "ul", "orderedlist": "ol", "row": "tr"
}

class Converter:
  def __init__(self, compounds):
    self.targets = {} # Doxygen ID: (header, name)
    for compound in compounds:
      if compound.get("kind") in ("struct", "union"):
        self.add_target(compound, compound.findtext("compoundname"))
      for member in compound.iter("memberdef"):
        if member.get("kind") != "variable":
          self.add_target(member, member.findtext("name"))

  def add_target(self, element, name):
    self.targets[element.get("id")] = (header_of(element), name)

  def inline(self, element, header):
    """ Converts the content of an element, except the blocks which a paragraph can't have """
    if element is None:
      return ""
    text = escape(element.text or "", quote=False)
    for child in element:
      text += self.element(child, header) + escape(child.tail or "", quote=False)
    return text

  def element(self, element, header):
    tag = element.tag
    if tag in ("simplesect", "parameterlist"): # not part of the text, see sections()
      return ""
    if tag == "sp":
      return " "
    if tag == "listitem":
      content = "".join(self.paragraph(para, header) for para in element)
      if len(element) == 1:
        content = content.replace("<p>", "").replace("</p>", "")
      return "<li>{}</li>".format(content)
    if tag == "entry":
      content = "".join(self.inline(para, header).strip() for para in element)
      return "<{0}>{1}</{0}>".format("th" if element.get("thead") == "yes" else "td", content)
    if tag == "programlisting":
      lines = "\n".join(self.inline(line, header) for line in element)
      return '<pre><code class="language-c">{}</code></pre>'.format(lines)

    content = self.inline(element, header)
    if tag == "ref":
      target = self.targets.get(element.get("refid"))
      if target is None:
        return content
      page = "" if target[0] == header else "../{}/".format(target[0])
      return '<a href="{}#{}">{}</a>'.format(page, target[1], content)
    if tag == "highlight":
      return content
    if tag == "table":
      return '<table class="table table-sm">{}</table>'.format(content.strip())
    if tag in simple_tags:
      return "<{0}>{1}</{0}>".format(simple_tags[tag], content.strip())
    raise ValueError("Unknown tag in the documentation: " + tag)

  def paragraph(self, para, header):
    """ Converts a paragraph, which Doxygen can put around lists, tables and code """
    blocks = ("itemizedlist", "orderedlist", "table", "programlisting")
    result, text = "", escape(para.text or "", quote=False)
    for child in para:
      if child.tag in blocks:
        result += "<p>{}</p>".format(text.strip()) if text.strip() else ""
        result += self.element(child, header)
        text = ""
      else:
        text += self.element(child, header)
      text += escape(child.tail or "", quote=False)
    return result + ("<p>{}</p>".format(text.strip()) if text.strip() else "")

  def paragraphs(self, element, header):
    if element is None:
      return ""
    return "".join(self.paragraph(para, header) for para in element.findall("para"))

  def documentation(self, element, header):
    detailed = element.find("detaileddescription")
    result = {
      "brief":       self.inline(element.find("briefdescription/para"), header).strip(),
      "description": self.paragraphs(detailed, header)
    }
    for section in detailed.iter("simplesect"):
      content = self.paragraphs(section, header)
      kind = section.get("kind")
      if kind == "par":
        title = section.findtext("title")
        result.setdefault("sections", []).append({ "title": title, "text": content })
      elif kind in ("since", "return", "note"):
        if content.count("<p>") == 1 and content.endswith("</p>"):
          content = content[len("<p>"):-len("</p>")]
        result[kind] = content
      else:
        raise ValueError("Unknown section in the documentation: " + kind)
    return { key: value for key, value in result.items() if value }

  def member(self, element, header):
    result = { "name": element.findtext("name") }
    kind   = element.get("kind")
    type   = self.inline(element.find("type"), header).strip()
    if kind == "typedef" or kind == "variable": # such as the pointers to functions
      result["declaration"] = declaration(type, result["name"], element.findtext("argsstring"))
    elif type:
      result["type"] = type
    if kind == "define":
      result["initializer"] = escape(element.findtext("initializer") or "", quote=False)
    result.update(self.documentation(element, header))
    if kind == "enum":
      result["fields"] = []
      for value in element.iter("enumvalue"):
        name, initializer = value.findtext("name"), value.findtext("initializer")
        item = { "name": name, "declaration": "<b>{}</b> {}".format(name, initializer or "").strip() }
        item.update(self.documentation(value, header))
        result["fields"].append(item)
    if kind == "function":
      descriptions = {}
      for item in element.iter("parameteritem"):
        text = self.paragraphs(item.find("parameterdescription"), header)
        for name in item.iter("parametername"):
          descriptions[name.text] = text
      result["params"] = []
      for param in element.findall("param"):
        name = param.findtext("declname")
        if name is None: # void
          continue
        result["params"].append({
          "name":        name,
          "type":        self.inline(param.find("type"), header).strip(),
          "description": descriptions.pop(name, "")
        })
      if descriptions:
        raise ValueError("{} has no parameter {}".format(result["name"], list(descriptions)))
    return result

def declaration(type, name, args):
  name = "<b>{}</b>".format(name)
  if type.endswith("()"): # function type
    type = type[:-len("()")] + " "
  elif not type.endswith("(*"):
    type += " "
  return type + name + escape(args or "", quote=False)

def header_of(element):
  return os.path.basename(element.find("location").get("file"))

def line_of(element):
  return int(element.find("location").get("line"))

def convert(converter, compounds, header, version):
  file = next(c for c in compounds if c.get("kind") == "file" and c.findtext("compoundname") == header)
  data = { "name": header, "location": "src/" + header, "doxygen_version": version }
  data.update(converter.documentation(file, header))

  members = [m for c in compounds if c.get("kind") in ("file", "group")
               for m in c.iter("memberdef") if header_of(m) == header]
  structs = [c for c in compounds if c.get("kind") in ("struct", "union") and header_of(c) == header]

  # The name to use for "typedef struct name {...} name_t;" is the last one
  aliases = {}
  for member in list(members):
    if member.get("kind") == "typedef":
      target = "".join(member.find("type").itertext()).split()
      if len(target) == 2 and target[0] in ("struct", "enum") and target[1] != member.findtext("name") \
      and any(target[1] in (e.findtext("name"), e.findtext("compoundname")) for e in members + structs):
        aliases[target[1]] = member.findtext("name")
        members.remove(member)

  definitions = []
  for kind in ("define", "enum", "struct", "typedef", "function"):
    if kind == "struct":
      items = []
      for struct in sorted(structs, key=line_of):
        item = { "name": struct.findtext("compoundname"), "type": struct.get("kind") }
        item.update(converter.documentation(struct, header))
        item["fields"] = [converter.member(m, header) for m in struct.iter("memberdef") if m.findtext("name")]
        items.append(item)
    else:
      found = sorted((m for m in members if m.get("kind") == kind), key=line_of)
      items = [converter.member(m, header) for m in found]
    for item in items:
      if item["name"] in aliases:
        item["name"] = aliases[item["name"]]
    if items:
      definitions.append({ "kind": kind, "members": items })
  data["definitions"] = definitions
  return data

def main():
  parser = argparse.ArgumentParser(description="generates the data of the API pages from the headers of sfizz.")
  parser.add_argument("sfizz_dir", type=str, help="path of a checkout of the sfizz repository")
  parser.add_argument("-o", "--output", type=str, default="data/sfizz/api", help="directory of the JSON files")
  args = parser.parse_args()

  with tempfile.TemporaryDirectory() as temp:
    subprocess.run(["doxygen", "-"], input=config.format(temp), text=True, cwd=args.sfizz_dir, check=True)
    xml = os.path.join(temp, "xml")
    compounds = []
    for name in sorted(os.listdir(xml)):
      if name.endswith(".xml") and name != "index.xml" and name != "Doxyfile.xml":
        root = ET.parse(os.path.join(xml, name)).getroot()
        version = root.get("version")
        compounds += root.findall("compounddef")

  converter = Converter(compounds)
  for header in headers:
    with open(os.path.join(args.output, header + ".json"), "w", encoding="utf-8") as file:
      json.dump(convert(converter, compounds, header, version), file, indent=2, ensure_ascii=False)
      file.write("\n")

if __name__ == "__main__":
  main()
