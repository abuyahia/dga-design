"""Reusable feedback composition. Statistics are optional, never fabricated."""
import html
import re
from math import isfinite
from pathlib import Path

ASSETS = 'final/s-components/service-rating/assets/'
STATES = {'service': ('default', 'open', 'submitted'), 'page': ('default', 'open-yes', 'open-no', 'submitted')}
# The note shown while no server is connected. styles/composites/feedback.js replaces it.
PREVIEW_NOTE = {'ar': 'معاينة محلية: لا يُرسل التقييم أو يُحفظ على خادم.',
                'en': 'Local preview: nothing is sent or stored on a server.'}
# Copy from Figma. Spelling slips in the file are corrected; see each analysis.md.
COMMON = {
    'ar': {'close_label': 'إغلاق', 'submit_label': 'إرسال', 'noscript': 'يتطلب إرسال التقييم تشغيل JavaScript.',
           'agreement': ('لمزيد من المعلومات يمكنك مراجعة', 'بيان المشاركة الإلكترونية', 'و', 'قواعد الاشتراك')},
    'en': {'close_label': 'Close', 'submit_label': 'Submit', 'noscript': 'Sending feedback needs JavaScript.',
           'agreement': ('For more information you may review', 'e-participation statement', 'and', 'rules of engagement.')},
}
SERVICE = {
    'ar': {'section_label': 'تقييم الخدمة', 'open_label': 'قيم هذه الخدمة', 'heading': 'أخبرنا عن رأيك في هذه الخدمة',
           'question': 'كيف تقيم هذه الخدمة؟', 'scale': 'قيم تجربتك من (1) ضعيف إلى (5) ممتاز',
           'comment_label': 'أخبرنا عن تجربتك في هذه الخدمة', 'rated_label': 'لقد قيّمت هذه الخدمة بـ',
           'success': 'تم إرسال ردك بنجاح!', 'average': 'تم تقييم هذه الخدمة بمتوسط', 'count': '{} تقييم',
           'empty': 'شاركنا تقييمك لهذه الخدمة', 'star': '{} من 5',
           'note': 'يرجى عدم تضمين معلومات شخصية أو مالية. سيتم إرسال تعليقك وتسجيله لغرض تحسين الخدمات.'},
    'en': {'section_label': 'Service rating', 'open_label': 'Rate this service', 'heading': 'Tell us what you think of this service',
           'question': 'How would you rate this service?', 'scale': 'Rate your experience from (1) poor to (5) excellent',
           'comment_label': 'Feedback', 'rated_label': 'You rated this service as',
           'success': 'Your feedback is submitted!', 'average': 'This service is rated with an average of', 'count': '{} reviews',
           'empty': 'Share your rating of this service', 'star': '{} out of 5',
           'note': 'Please don’t include personal or financial information. Your review will be submitted and recorded to improve services.'},
}
PAGE = {
    'ar': {'question': 'هل كانت هذه الصفحة مفيدة؟', 'yes_label': 'نعم', 'no_label': 'لا',
           'reasons_label': 'من فضلك أخبرنا بالسبب', 'reasons_hint': '(يمكنك تحديد خيارات متعددة)',
           'comment_label': 'تعليق', 'gender_label': 'أنا', 'success': 'تم إرسال ردك بنجاح',
           'percentage': '{}% من المستخدمين قالوا نعم من {} تعليقًا',
           'yes': ('المحتوى ذو صلة', 'لقد كانت مكتوبة بشكل جيد', 'جعل التخطيط من السهل القراءة', 'شيء آخر'),
           'no': ('المحتوى غير ذي صلة', 'المحتوى غير دقيق', 'المحتوى طويل جدًا', 'شيء آخر'),
           'gender': ('ذكر', 'أنثى', 'أفضّل ألا أقول')},
    'en': {'question': 'Was this page useful?', 'yes_label': 'Yes', 'no_label': 'No',
           'reasons_label': 'Please tell us why', 'reasons_hint': '(you can select multiple options)',
           'comment_label': 'Feedback', 'gender_label': 'I’m', 'success': 'Your feedback is submitted!',
           'percentage': '{}% of users said Yes from {} Feedbacks',
           'yes': ('Content is relevant', 'It was well written', 'The layout made it easy to read', 'Something else'),
           'no': ('Content is not relevant', 'Content is not accurate', 'Content is too long', 'Something else'),
           'gender': ('Male', 'Female', 'I prefer not to say')},
}


def render_feedback(kind, subject, render, stats=None, prefix=None, state='default', lang='ar', connected=False, score=None, comment='', labels=None):
    """Render one feedback section.

    `state`, `score` and `comment` draw a section that is already open or submitted; the
    script continues from there. `connected` drops the local preview note, so set it only
    when a submit handler is attached. `labels` replaces single texts of the copy, such as
    the subject of the rating; keys are those of SERVICE and PAGE.
    """
    if kind not in STATES:
        raise ValueError('Unknown feedback kind')
    if state not in STATES[kind]:
        raise ValueError('Unknown feedback state')
    if lang not in COMMON:
        raise ValueError('Unknown feedback language')
    if score is not None and (type(score) is not int or not 1 <= score <= 5):
        raise ValueError('Invalid feedback score')
    copy = {**COMMON[lang], **(SERVICE if kind == 'service' else PAGE)[lang]}
    if set(labels or ()) - set(copy):
        raise ValueError('Unknown feedback label')
    copy.update(labels or {})
    ident = prefix or kind + '-feedback'
    is_open = state.startswith('open')
    values = {**copy, 'id': ident, 'subject': subject, 'state': 'open' if is_open else state, 'comment': comment,
              'language': '' if lang == 'ar' else f' lang="{lang}" dir="ltr"',
              'form_hidden': '' if is_open else ' hidden', 'result_hidden': '' if state == 'submitted' else ' hidden',
              'agreement': _agreement(copy['agreement'], lang)}
    slots = ('language', 'summary_hidden', 'form_hidden', 'result_hidden', 'agreement', 'statistics')
    if kind == 'service':
        values.update(
            summary_hidden='' if state == 'default' else ' hidden', expanded=str(is_open).lower(),
            note=copy['note'] if connected else PREVIEW_NOTE[lang], statistics=_service_statistics(stats, copy),
            stars=''.join(_star_input(i, copy, score) for i in range(1, 6)),
            score=f'({score or 5}.0)', result_stars=display_stars(score or 5))
        return render('final/s-components/service-rating/template.html', values, (*slots, 'stars', 'result_stars'))
    choice = state[5:] if is_open else ''
    note_id = html.escape(ident, quote=True) + '-note'
    genders = ''.join(render('final/components/radio/template.html', {'name': 'gender', 'value': value, 'label': label, 'attributes': ''}, ('attributes',))
                      for value, label in zip(('male', 'female', 'unspecified'), copy['gender']))
    values.update(
        summary_hidden=' hidden' if state == 'submitted' else '', choice=f' data-choice="{choice}"' if choice else '',
        yes_expanded=str(choice == 'yes').lower(), no_expanded=str(choice == 'no').lower(),
        note='' if connected else f'<p class="feedback-note" id="{note_id}">{PREVIEW_NOTE[lang]}</p>',
        describedby='' if connected else f' aria-describedby="{note_id}"',
        statistics=_page_statistics(stats, copy), reasons=_reasons(copy, choice), gender_options=genders)
    return render('final/s-components/page-feedback/template.html', values, (*slots, 'choice', 'note', 'describedby', 'reasons', 'gender_options'))


def _checked_statistics(stats, key, maximum):
    """Return (value, count), or None when there is nothing to show."""
    if stats is None:
        return None
    count, value = stats.get('count'), stats.get(key)
    if type(count) is not int or count < 0:
        raise ValueError('Feedback count must be a nonnegative integer')
    if type(value) not in (float, int) or not isfinite(value) or not 0 <= value <= maximum:
        raise ValueError('Invalid feedback statistic')
    return (value, count) if count else None


def _service_statistics(stats, copy):
    checked = _checked_statistics(stats, 'average', 5)
    if not checked:
        return f'<p>{copy["empty"]}</p>' + display_stars(0)
    value, count = checked
    return (f'<p>{copy["average"]} <strong>{value}</strong></p><div class="service-rating-score">' + display_stars(value)
            + f'<p class="feedback-statistics">{copy["count"].format(count)}</p></div>')


def _page_statistics(stats, copy):
    checked = _checked_statistics(stats, 'percentage', 100)
    return f'<p class="feedback-statistics">{copy["percentage"].format(*checked)}</p>' if checked else ''


def _agreement(parts, lang):
    review, statement, conjunction, rules = parts
    link = '<a class="link link--md link--inline" href="https://my.gov.sa/{}/content/{}#section-1">{}</a>'
    return (f'<p class="feedback-agreement"><span>{review}</span> ' + link.format(lang, 'e-participation', statement)
            + f' <span>{conjunction}</span> ' + link.format(lang, 'subscribe', rules) + '</p>')


def _reasons(copy, choice):
    source = (Path(__file__).resolve().parents[1] / 'final/components/checkbox/template.html').read_text()
    box = re.search(r'<label class="checkbox checkbox--md checkbox--primary">(.*?)</label>', source, re.S)[1]

    def reason(group, i, label):
        off = group != choice
        control = re.sub(r'<input[^>]+>', f'<input type="checkbox" class="checkbox__input" name="reason" value="{i}"{" disabled" if off else ""}>', box)
        return (f'<label class="feedback-reason" data-reason-group="{group}"{" hidden" if off else ""}>'
                f'<span class="checkbox checkbox--md checkbox--primary">{control}</span><span>{html.escape(label)}</span></label>')
    return ''.join(reason(group, i, label) for group in ('yes', 'no') for i, label in enumerate(copy[group]))


def _star_input(i, copy, score):
    name = 'Selected' if score and i <= score else 'Normal'
    return (f'<label class="rating__star"><input type="radio" name="score" value="{i}" aria-label="{copy["star"].format(i)}" required'
            f'{" checked" if i == score else ""}><img class="rating__star-icon" src="{ASSETS}default-imgSizeMediumState{name}StyleBrand.svg" width="32" height="32" alt=""></label>')


def display_stars(value):
    names = ['Selected' if value >= i else 'Half' if value >= i - 0.5 else 'Normal' for i in range(1, 6)]
    return '<span class="rating rating--md rating--brand" dir="ltr" aria-hidden="true">' + ''.join(
        '<span class="rating__star"><img class="rating__star-icon" width="32" height="32" alt="" src="' + ASSETS
        + ('default-imgRatingStar.svg' if name == 'Half' else f'default-imgSizeMediumState{name}StyleBrand.svg') + '"></span>' for name in names) + '</span>'
