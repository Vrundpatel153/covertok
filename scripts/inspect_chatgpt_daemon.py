import urllib.request
import json

def post(payload):
    req = urllib.request.Request(
        'http://127.0.0.1:9333/action',
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

print('Screenshot:', post({'action': 'screenshot', 'path': 'scripts/chatgpt_now.png'}))

fn = r'''() => {
    const imgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).filter(i => !i.closest('form') && !i.closest('[data-testid*="attachment"]') && (i.naturalWidth >= 200 || i.width >= 200));
    const composerImgs = Array.from(document.querySelectorAll('form img, [data-testid*="attachment"]'));
    const txt = document.querySelector('#prompt-textarea') || document.querySelector('div[contenteditable="true"]');
    const stopBtn = document.querySelector('button[data-testid="stop-button"], button[aria-label="Stop streaming"]');
    const btns = Array.from(document.querySelectorAll('form button')).map(b => ({
        testid: b.getAttribute('data-testid'),
        aria: b.getAttribute('aria-label'),
        disabled: b.disabled || b.getAttribute('aria-disabled') === 'true',
        txt: b.innerText.trim()
    }));
    const alerts = Array.from(document.querySelectorAll('[role="alert"], .text-token-text-error')).map(a => a.innerText);
    return {
        url: location.href,
        title: document.title,
        assistantImgsCount: imgs.length,
        assistantImgsLast: imgs.length ? imgs[imgs.length - 1].src : null,
        composerAttachmentsCount: composerImgs.length,
        composerText: txt ? (txt.innerText || txt.value || '').slice(0, 120) : null,
        generating: !!stopBtn,
        formButtons: btns,
        alerts
    };
}'''

dom = post({'action': 'eval', 'fn': fn})
print('DOM:', json.dumps(dom, indent=2))
