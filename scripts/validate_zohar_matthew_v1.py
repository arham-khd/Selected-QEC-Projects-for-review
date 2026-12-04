"""Execute only the self-contained core and synthetic tests, never Drive/hardware cells."""
import ast,json,pathlib
path=pathlib.Path("willow/exact-and-frontier/Zohar_Matthew_result_reproduction_v1.ipynb")
nb=json.loads(path.read_text())
assert nb["nbformat"]==4
namespace={"__name__":"__main__"}
roles={}
for cell in nb["cells"]:
    if cell["cell_type"]!="code":continue
    assert cell["execution_count"] is None and cell["outputs"]==[]
    source="".join(cell["source"]);ast.parse(source)
    role=cell["metadata"].get("zmr_role")
    if role in ("core","tests","plots_helpers"):roles[role]=source
assert set(roles)=={"core","tests","plots_helpers"}
core_ast=ast.parse(roles["core"])
raw=ast.literal_eval(core_ast.body[0].value);ast.parse(raw)
exec(compile(roles["core"],"notebook-core-cell","exec"),namespace)
exec(compile(roles["plots_helpers"],"notebook-plot-helpers","exec"),namespace)
exec(compile(roles["tests"],"notebook-test-cell","exec"),namespace)
print("NOTEBOOK VALIDATION AND SYNTHETIC PIPELINE CHECKS PASSED")
