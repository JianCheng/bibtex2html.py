"""Tests for reading publication configuration files."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from bibtex2html import bibtex2html


class ConfigEncodingTest(unittest.TestCase):
    @mock.patch('locale.getpreferredencoding', return_value='gbk')
    def test_author_names_on_a_gbk_system(self, _encoding):
        """Read UTF-8 files even when GBK would silently corrupt the names."""
        names = '["San Zhang", "张三"]'
        contents = '[params]\nauthor_names_highlighted = ' + names
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'papers.ini'
            for encoding in ('utf-8', 'utf-8-sig', 'gbk'):
                with self.subTest(encoding=encoding):
                    path.write_text(contents, encoding=encoding)
                    config = bibtex2html.read_config(str(path))
                    self.assertEqual(config.get('params', 'author_names_highlighted'), names)
