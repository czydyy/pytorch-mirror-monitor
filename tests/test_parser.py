"""Unit tests for PEP 503 parsing, route classification, and semantic hashing."""

from mirror_monitor.parser import (
    classify_href_route,
    compute_semantic_hash,
    extract_comment_marker,
    parse_package_index,
    parse_root_index,
)


def test_parse_root_index_dynamic_and_clean():
    html = """
    <!DOCTYPE html>
    <html><body>
      <a href="torch/">torch</a><br/>
      <a href="numpy/">NumPy</a><br/>
      <a href="torch_stable.html">torch_stable.html</a><br/>
      <a href="nvidia-cublas/">nvidia-cublas</a><br/>
    </body></html>
    <!--TIMESTAMP 1797319374-->
    """
    pkgs = parse_root_index(html)
    assert pkgs == ["numpy", "nvidia-cublas", "torch"]
    assert extract_comment_marker(html) == "TIMESTAMP:1797319374"


def test_semantic_hash_ignores_timestamp_comment_and_mirror_host():
    official_html = """
    <!DOCTYPE html>
    <html><body>
      <a href="https://download-r2.pytorch.org/whl/cpu/torch-2.15.0%2Bcpu-cp312-cp312-manylinux_2_28_x86_64.whl#sha256=aaaa1111"
         data-core-metadata="sha256=bbbb2222"
         data-upload-time="2026-10-28T13:20:33Z">torch-2.15.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl</a><br/>
    </body></html>
    <!--TIMESTAMP 1797319375-->
    """
    rebuilt_official_html = official_html.replace("1797319375", "1799999999")
    sjtu_html = """
    <!DOCTYPE html>
    <html><body>
      <a href="/pytorch-wheels/cpu/torch-2.15.0%2Bcpu-cp312-cp312-manylinux_2_28_x86_64.whl#sha256=aaaa1111"
         data-core-metadata="sha256=bbbb2222">torch-2.15.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl</a><br/>
    </body></html>
    """
    _, f_off = parse_package_index(official_html)
    _, f_rebuilt = parse_package_index(rebuilt_official_html)
    _, f_sjtu = parse_package_index(sjtu_html)

    assert compute_semantic_hash(f_off) == compute_semantic_hash(f_rebuilt)
    assert compute_semantic_hash(f_off) == compute_semantic_hash(f_sjtu)
    assert f_off["torch-2.15.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl"].upload_time == "2026-10-28T13:20:33Z"
    assert f_sjtu["torch-2.15.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl"].upload_time == ""


def test_parse_package_index_handles_duplicates_and_yanked():
    html = """
    <a href="/whl/a.whl#sha256=111">a.whl</a>
    <a href="/whl/a.whl#sha256=111">a.whl</a>
    <a href="/whl/b.whl#sha256=222" data-yanked="" data-requires-python="&gt;=3.10">b.whl</a>
    """
    total, files = parse_package_index(html)
    assert total == 3
    assert len(files) == 2
    assert files["a.whl"].occurrences == 2
    assert files["b.whl"].yanked == "true"
    assert files["b.whl"].requires_python == ">=3.10"


def test_classify_href_route():
    assert classify_href_route("https://download-r2.pytorch.org/whl/cpu/torch.whl#sha256=x") == "pytorch_r2"
    assert classify_href_route("/whl/cpu/certifi.whl#sha256=x") == "pytorch_whl"
    assert classify_href_route("/pytorch-wheels/cpu/torch.whl#sha256=x") == "sjtu_pytorch"
    assert classify_href_route("/pypi-packages/packages/numpy.whl#sha256=x") == "sjtu_pypi"
    assert classify_href_route("https://files.pythonhosted.org/packages/numpy.whl") == "pypi_official"
    assert classify_href_route("https://pypi.nvidia.com/nvidia-cublas/a.whl") == "nvidia_com"
    assert classify_href_route("https://pypi.nvidia.cn/nvidia-cublas/a.whl") == "nvidia_cn"
