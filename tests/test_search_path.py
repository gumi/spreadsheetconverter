import os
from pathlib import Path

from spreadsheetconverter.scripts.convert import main
from spreadsheetconverter.utils import search_path


def test_windows_search_paths(tmp_path, monkeypatch):
    # Exercise Windows path lists even on POSIX CI.
    monkeypatch.setattr(os, 'pathsep', ';')
    for name in ('SSC_SEARCH_PATH', 'SSC_YAML_SEARCH_PATH', 'SSC_XLS_SEARCH_PATH'):
        monkeypatch.delenv(name)
    monkeypatch.setenv('SSC_JSON_BASE_PATH', str(tmp_path))
    monkeypatch.setattr('spreadsheetconverter.config.YAML_CACHE', {})

    sample = Path(__file__).resolve().parents[1] / 'sample'
    empty = tmp_path / 'first directory'
    empty.mkdir()
    main(['ssconvert', 'dummy1.yaml',
          '--search_path', str(empty), str(sample),
          '--yaml_search_path', str(empty), str(sample / 'yaml'),
          '--xls_search_path', str(empty), str(sample / 'xls')])

    assert (tmp_path / 'dummy1.json').is_file()
    assert os.environ['SSC_YAML_SEARCH_PATH'] == f"{empty};{sample / 'yaml'}"
    assert os.environ['SSC_XLS_SEARCH_PATH'] == f"{empty};{sample / 'xls'}"
    assert os.environ['SSC_SEARCH_PATH'] == f'{empty};{sample}'
    monkeypatch.setenv('SSC_YAML_SEARCH_RECURSIVE', '0')
    assert search_path('sample.py', recursive_env='SSC_YAML_SEARCH_RECURSIVE') == str(sample / 'sample.py')
