HTML_FILE = "index.html"
STYLES_FILE = "styles.css"

html_splitted : list[str] = []
out : str
with open(HTML_FILE, "r") as html:
    html_splitted = html.read().split("-- HERE GOES STYLES --")
with open(STYLES_FILE, "r") as css:
    html_first_part: str = html_splitted[0]
    out = html_first_part + css.read() + html_splitted[-1]
with open("out.html", "w") as out_file:
    out.write(out_file)
