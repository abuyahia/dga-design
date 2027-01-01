"""Build template.html and the showcase of Cookies Banner from one markup source.

Texts come from the DGA Figma file (see reference.json).
Run: python3 scripts/build_cookies_banner.py
"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'final/s-components/cookies-banner'
COOKIE = ''.join(f'<path d="{d}"/>' for d in (
    'M8.96484 8.95823C8.96484 9.41847 8.59175 9.79156 8.13151 9.79156H8.12403C7.66379 9.79156 7.29069 9.41847 7.29069 8.95823C7.29069 8.49799 7.66379 8.1249 8.12403 8.1249H8.13151C8.59175 8.1249 8.96484 8.498 8.96484 8.95823Z',
    'M3.96484 8.1249C4.42508 8.1249 4.79818 7.7518 4.79818 7.29157C4.79818 6.83133 4.42508 6.45823 3.96484 6.45823H3.95736C3.49712 6.45823 3.12403 6.83133 3.12403 7.29157C3.12403 7.7518 3.49712 8.1249 3.95736 8.1249H3.96484Z',
    'M9.79818 13.9582C9.79818 14.4185 9.42508 14.7916 8.96484 14.7916H8.95736C8.49712 14.7916 8.12403 14.4185 8.12403 13.9582C8.12403 13.498 8.49712 13.1249 8.95736 13.1249H8.96484C9.42508 13.1249 9.79818 13.498 9.79818 13.9582Z',
    'M7.73361 4.40017C7.97769 4.1561 7.97769 3.76037 7.73361 3.51629C7.48953 3.27221 7.0938 3.27221 6.84973 3.51629L6.01639 4.34962C5.77231 4.5937 5.77231 4.98943 6.01639 5.23351C6.26047 5.47758 6.6562 5.47758 6.90028 5.23351L7.73361 4.40017Z',
    'M13.5669 10.183C13.811 10.427 13.811 10.8228 13.5669 11.0668L12.7336 11.9002C12.4895 12.1443 12.0938 12.1443 11.8497 11.9002C11.6056 11.6561 11.6056 11.2604 11.8497 11.0163L12.6831 10.183C12.9271 9.93888 13.3229 9.93888 13.5669 10.183Z',
    'M4.34973 11.9002C4.10565 11.6561 4.10565 11.2604 4.34973 11.0163C4.5938 10.7722 4.98953 10.7722 5.23361 11.0163L6.06694 11.8496C6.31102 12.0937 6.31102 12.4894 6.06694 12.7335C5.82286 12.9776 5.42714 12.9776 5.18306 12.7335L4.34973 11.9002Z',
)) + ('<path fill-rule="evenodd" clip-rule="evenodd" d="M0 8.9539C0 3.58448 4.88793 -0.496319 10.0123 0.0489001C10.4839 0.0990778 11.0592 0.225362 11.2971 0.784574C11.3965 1.01816 11.4014 1.25922 11.3924 1.4446C11.3843 1.61195 11.3595 1.8036 11.3353 1.99047L11.3264 2.05955C11.241 2.72474 11.476 3.33722 11.8485 3.62701C11.9302 3.69053 12.0281 3.76806 12.1089 3.85235C12.1952 3.94246 12.3038 4.08206 12.3493 4.28083C12.3943 4.47787 12.3581 4.64932 12.3223 4.76449C12.2885 4.87316 12.2371 4.98502 12.1944 5.07693C12.072 5.34006 12.1123 5.6778 12.3457 5.99759C12.5796 6.31815 12.9554 6.53882 13.3469 6.5551C13.4866 6.5609 13.6363 6.56767 13.7686 6.58821C13.9074 6.60977 14.0807 6.65353 14.2457 6.76822C14.415 6.88585 14.5179 7.0376 14.5873 7.17509C14.652 7.30322 14.7024 7.45011 14.7474 7.58932C14.9299 8.15363 15.4269 8.53033 15.9912 8.62918C16.0822 8.64511 16.183 8.66128 16.2837 8.67744C16.4329 8.70138 16.582 8.72529 16.6984 8.74833C16.9044 8.78909 17.1611 8.85199 17.3834 8.99529C17.642 9.16198 17.8144 9.40968 17.8826 9.72557C17.9427 10.0043 17.9163 10.3109 17.8571 10.6234C17.0703 14.7778 13.4056 17.9166 9.0066 17.9166C4.03549 17.9166 0 13.907 0 8.9539Z'
       'M9.88008 1.29188C5.45635 0.821213 1.25 4.36472 1.25 8.9539C1.25 13.2104 4.71965 16.6666 9.0066 16.6666C12.7985 16.6666 15.9527 13.9615 16.6289 10.3908C16.6658 10.1964 16.6693 10.0854 16.6655 10.0281L16.6574 10.0252L16.6454 10.0212C16.6009 10.0066 16.5404 9.9913 16.4558 9.97457C16.3499 9.95361 16.2488 9.93763 16.1283 9.91859C16.0286 9.90282 15.9155 9.88495 15.7756 9.86044C14.8224 9.69348 13.9031 9.04079 13.5581 7.97394C13.5354 7.90394 13.5178 7.85293 13.5037 7.81533C13.4552 7.81141 13.3894 7.80794 13.295 7.80402C12.479 7.77009 11.7672 7.32548 11.3359 6.7344C10.9106 6.15156 10.7078 5.34721 11.045 4.58501C10.2654 3.95338 9.96192 2.87129 10.0866 1.90039L10.0945 1.83836C10.1206 1.63631 10.1384 1.49797 10.1439 1.38406C10.1448 1.36562 10.1452 1.34959 10.1454 1.33575C10.0922 1.32182 10.0082 1.30552 9.88008 1.29188Z"/>')
CLOSE = ('<svg class="btn-close__icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path transform="translate(5.25 5.25)" fill-rule="evenodd" d="M0.21967 0.21967C0.512563 -0.0732233 0.987437 -0.0732233 1.28033 0.21967L6.75 5.68934L12.2197 0.21967C12.5126 -0.0732229 12.9874 -0.0732229 13.2803 0.21967C13.5732 0.512563 13.5732 0.987437 13.2803 1.28033L7.81066 6.75L13.2803 12.2197C13.5732 12.5126 13.5732 12.9874 13.2803 13.2803C12.9874 13.5732 12.5126 13.5732 12.2197 13.2803L6.75 7.81066L1.28033 13.2803C0.987437 13.5732 0.512563 13.5732 0.21967 13.2803C-0.0732233 12.9874 -0.0732233 12.5126 0.21967 12.2197L5.68934 6.75L0.21967 1.28033C-0.0732229 0.987437 -0.0732229 0.512563 0.21967 0.21967Z"/></svg>')
CATEGORIES = ('necessary', 'performance', 'functional', 'targeting')
VIEWS = ('default', 'manage', 'message')
TEXT = {
    'ar': {
        'titles': ('ملفات تعريف الارتباط', 'إدارة ملفات تعريف الارتباط', 'ملفات تعريف الارتباط'), 'close': 'إغلاق',
        'texts': ('هذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف الارتباط.',
                  'عند زيارة أي موقع على الويب، قد يخزّن هذا الأخير المعلومات على المستعرض أو يستردها على شكل ملفات تعريف ارتباط على الأغلب. وقد تكون هذه المعلومات عنك أو عن تفضيلاتك أو عن جهازك أو قد يتم استخدامها ليعمل الموقع كما تتوقع. لا تعرّف المعلومات عنك عادةً مباشرةً، ولكنها قد تمنحك تجربة ويب أكثر تخصيصًا. يمكنك اختيار عدم السماح ببعض أنواع ملفات تعريف الارتباط. انقر فوق عناوين الفئات المختلفة لمعرفة المزيد وتغيير إعداداتنا الافتراضية. ومع ذلك، يجب أن تعرف أن حظر بعض أنواع ملفات تعريف الارتباط قد يؤثر في تجربتك على الموقع وفي الخدمات التي يمكننا تقديمها.',
                  'شكرًا! تم تسجيل استجابتك بنجاح. إذا كنت ترغب في تعديل الإجابة أو تغييرها، يمكنك الرجوع عبر الضغط على زر تراجع.'),
        'policy': 'سياسة الخصوصية', 'accept': 'قبول', 'reject': 'رفض', 'manage': 'إدارة ملفات تعريف الارتباط', 'confirm': 'تأكيد خياراتي', 'reject_all': 'رفض الكل', 'undo': 'تراجع',
        'categories': ('ملفات تعريف الارتباط هذه ضرورية للغاية (نشطة دائماً)', 'ملفات تعريف الارتباط الخاصة بالأداء', 'ملفات تعريف الارتباط الوظيفية', 'ملفات تعريف الارتباط المُستهدِفة'),
    },
    'en': {
        'titles': ('Cookies', 'Manage Cookies', 'Cookies'), 'close': 'Close',
        'texts': ('Use of Cookies by this site is just to guarantee Ease of Access and better user experience while browsing. Continuation of your browsing acknowledges your approval for Terms and Conditions of this site and its use of Cookies.',
                  'When you visit any website, it may store or retrieve information on your browser, mostly in the form of cookies. This information might be about you, your preferences or your device and is mostly used to make the site work as you expect it to. The information does not usually directly identify you, but it can give you a more personalized web experience. Because we respect your right to privacy, you can choose not to allow some types of cookies. Click on the different category headings to find out more and change our default settings. However, blocking some types of cookies may impact your experience of the site and the services we are able to offer.',
                  'Thank you! Your response has been successfully recorded. If you wish to modify or change your answer, you can go back by clicking the Undo button.'),
        'policy': 'Privacy Policy', 'accept': 'Accept', 'reject': 'Reject', 'manage': 'Manage Cookies', 'confirm': 'Confirm My Choices', 'reject_all': 'Reject All', 'undo': 'Undo',
        'categories': ('Strictly Necessary Cookies (Always Active)', 'Performance Cookies', 'Functional Cookies', 'Targeting Cookies'),
    },
}


def button(style, action, label):
    return f'      <button class="btn btn--{style} btn--md" type="button" data-cookies-action="{action}"><span class="btn__text">{e(label)}</span></button>\n'


def view(name, lang, uid, hidden=False):
    """One state of the banner. Figma: property Type."""
    t, i = TEXT[lang], VIEWS.index(name)
    extra = ''
    if name == 'default':
        extra = f'      <a class="link link--primary link--md" href="#privacy">{e(t["policy"])}</a>\n'
        actions = button('primary', 'accept', t['accept']) + button('secondary-outline', 'reject', t['reject']) + button('subtle', 'manage', t['manage'])
    elif name == 'manage':
        actions = button('primary', 'confirm', t['confirm']) + button('secondary-outline', 'reject', t['reject_all'])
    else:
        actions = button('subtle', 'undo', t['undo'])
    switches = ''
    if name == 'manage':
        switches = f'    <div class="cookies-banner__options" role="group" aria-labelledby="{uid}-{name}-title">\n' + ''.join(
            '      <div class="switch-field"><label class="switch-field__row"><span class="switch">'
            f'<input class="switch__input" type="checkbox" role="switch" name="{key}" checked{" disabled" if key == "necessary" else ""}><span class="switch__track" aria-hidden="true"></span></span>'
            f'<span class="switch-field__label">{e(label)}</span></label></div>\n' for key, label in zip(CATEGORIES, t['categories'])) + '    </div>\n'
    return (f'  <div class="cookies-banner__view" data-cookies-view="{name}"{" hidden" if hidden else ""}>\n'
            '    <div class="cookies-banner__header">\n'
            f'      <span class="cookies-banner__icon" aria-hidden="true"><svg viewBox="0 0 20 20" fill="currentColor" focusable="false"><g transform="translate(1.04167 1.04167)">{COOKIE}</g></svg></span>\n'
            f'      <h2 class="cookies-banner__title" id="{uid}-{name}-title" aria-describedby="{uid}-{name}-text">{e(t["titles"][i])}</h2>\n'
            f'      <button class="btn-close cookies-banner__close" type="button" aria-label="{e(t["close"])}" data-cookies-action="close">{CLOSE}</button>\n'
            '    </div>\n'
            f'    <div class="cookies-banner__content">\n      <p class="cookies-banner__text" id="{uid}-{name}-text">{e(t["texts"][i])}</p>\n{extra}    </div>\n{switches}'
            f'    <div class="cookies-banner__actions">\n{actions}    </div>\n  </div>\n')


def banner(lang, uid, views=VIEWS, attributes='', classes=''):
    """attributes adds data-cookies-banner and hidden for a working banner."""
    return (f'<section class="cookies-banner{classes}" id="{uid}" aria-label="{e(TEXT[lang]["titles"][0])}"{attributes}>\n'
            + ''.join(view(name, lang, uid, hidden=i > 0) for i, name in enumerate(views)) + '</section>\n')


LIVE = ' data-cookies-banner hidden'


def showcase():
    def row(label, props, content, direction):
        return (f'<div class="showcase__row" data-props="{props}"><span class="showcase__label">{label}</span>'
                f'<div class="showcase__item" dir="{direction}" lang="{"ar" if direction == "rtl" else "en"}" style="flex:1;min-inline-size:0">\n{content}</div></div>\n')
    body = ''
    for lang, direction, rtl, heading in (('ar', 'rtl', 'Yes', 'Arabic'), ('en', 'ltr', 'No', 'English')):
        rows = ''.join(row(label, f'RTL={rtl}, Type={label}', banner(lang, f'{lang}-{name}', (name,)), direction)
                       for name, label in zip(VIEWS, ('Default', 'Manage Cookies', 'Message')))
        body += f'<section class="variant"><h2 class="variant__title">{heading}</h2><div class="showcase">{rows}</div></section>\n'
    live = ''.join(f'<button class="btn btn--primary btn--md" type="button" data-cookies-open="live-{lang}"><span class="btn__text">{label}</span></button> '
                   for lang, label in (('ar', 'عربي'), ('en', 'English')))
    body += f'<section class="variant"><h2 class="variant__title">Working banner at the bottom of the page</h2><div class="showcase"><div class="showcase__row"><span class="showcase__label">Open</span><div class="showcase__item">{live}</div></div></div></section>\n'
    fixed = ''.join(f'<div lang="{lang}" dir="{direction}">\n{banner(lang, "live-" + lang, attributes=LIVE, classes=" cookies-banner--fixed")}</div>\n' for lang, direction in (('ar', 'rtl'), ('en', 'ltr')))
    links = ''.join(f'<link rel="stylesheet" href="{path}">\n' for path in (
        '../../../../assets/fonts/fonts.css', '../../../../token.css', '../../../../styles/base/global.css', '../../../components/button/button.css', '../../../components/link/link.css',
        '../../../components/switch/switch.css', '../cookies-banner.css', '../../../components/_showcase/showcase.css'))
    return ('<!DOCTYPE html>\n<html lang="en" dir="ltr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Cookies Banner — Showcase</title>\n'
            + links + '<script src="../../../components/_showcase/showcase.js" defer></script>\n<script src="../cookies-banner.js" defer></script>\n</head>\n'
            '<body data-showcase data-current-component="cookies-banner" data-showcase-title="Cookies Banner Showcase">\n<div data-showcase-shell>\n<main data-showcase-content class="page">\n'
            + body + '</main>\n</div>\n' + fixed + '</body>\n</html>\n')


def main():
    (BASE / 'showcases').mkdir(parents=True, exist_ok=True)
    (BASE / 'template.html').write_text(
        '<!-- Cookies Banner: see cookies-banner.contract.md. Generated by scripts/build_cookies_banner.py.\n'
        '     Put it at the start of <body>, after the skip link: keyboard users then reach it first. The script shows it; data-cookies-key keeps the choice in the browser. -->\n'
        + banner('ar', 'cookies', attributes=LIVE + ' data-cookies-key="cookies-choice"', classes=' cookies-banner--fixed'))
    (BASE / 'showcases/index.html').write_text(showcase())


if __name__ == '__main__':
    main()
