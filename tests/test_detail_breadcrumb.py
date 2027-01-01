import unittest

from scripts.page_intro_markup import detail_breadcrumb_items

DEFAULT = {'label': 'أخبار الهيئة', 'href': 'news.html'}


class DetailBreadcrumbTests(unittest.TestCase):
    def test_default_parent_is_preserved(self):
        items = detail_breadcrumb_items({}, 'خبر', DEFAULT)
        self.assertEqual(items[1], DEFAULT)
        self.assertEqual(items[2], {'label': 'خبر', 'current': True})

    def test_product_parent_overrides_default(self):
        page = {'breadcrumb_parent': {'label': 'أخبار الأمانة', 'href': 'news.html'}}
        self.assertEqual(detail_breadcrumb_items(page, 'خبر', DEFAULT)[1]['label'], 'أخبار الأمانة')

    def test_unsafe_parent_is_rejected(self):
        for parent in ({'label': 'x', 'href': 'https://example.com'}, {'label': ' ', 'href': 'news.html'}, {'label': 'x'}):
            with self.assertRaises(ValueError):
                detail_breadcrumb_items({'breadcrumb_parent': parent}, 'خبر', DEFAULT)


if __name__ == '__main__':
    unittest.main()
