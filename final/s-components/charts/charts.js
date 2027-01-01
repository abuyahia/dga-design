/* Draws a line, bar or pie chart from the HTML table inside [data-charts].
   The table stays in the page for assistive technology and for pages without JavaScript. */
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const MAX_SERIES = 6;
  const NICE = [1, 2, 2.5, 5, 10];
  const mounted = new WeakMap();
  const canvas = document.createElement('canvas').getContext('2d');
  let uid = 0;

  const el = (name, attrs = {}, parent = null, text = null) => {
    const node = document.createElementNS(NS, name);
    Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, value));
    if (text !== null) node.textContent = text;
    if (parent) parent.append(node);
    return node;
  };
  const n = value => String(+value.toFixed(3));

  /* ---- Data ---- */
  function number(cell) {
    if (!cell) return null;
    const raw = (cell.dataset.value ?? cell.textContent)
      .replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d))
      .replace(/٫/g, '.')
      .replace(/−/g, '-')
      .replace(/[\s,٬%٪\u200e\u200f\u061c]/g, '');
    return /^[-+]?(\d+\.?\d*|\.\d+)$/.test(raw) ? Number(raw) : null;
  }

  function read(table) {
    const text = cell => cell ? cell.textContent.trim().replace(/\s+/g, ' ') : '';
    const head = [...(table.tHead?.rows[0]?.cells ?? [])];
    const rows = [...table.tBodies].flatMap(body => [...body.rows]).filter(row => row.cells.length > 1);
    return {
      corner: text(head[0]),
      series: head.slice(1).map((cell, s) => ({name: text(cell), values: rows.map(row => number(row.cells[s + 1]))})),
      categories: rows.map(row => text(row.cells[0]))
    };
  }

  /* Linear axis with at most eight steps; whole numbers get whole steps. */
  function axis(values) {
    const low = Math.min(0, ...values);
    let high = Math.max(0, ...values);
    if (low === high) high = 1;
    const whole = values.every(Number.isInteger);
    const raw = (high - low) / 8;
    for (let power = Math.floor(Math.log10(raw)); ; power += 1) {
      for (const base of NICE) {
        const step = Number((base * 10 ** power).toPrecision(12));
        if (step < raw || (whole && !Number.isInteger(step))) continue;
        const from = Math.floor(low / step + 1e-9), to = Math.ceil(high / step - 1e-9);
        if (to - from > 8) continue;
        const ticks = [];
        for (let i = from; i <= to; i += 1) ticks.push(Number((i * step).toPrecision(12)));
        return {ticks, min: ticks[0], max: ticks[ticks.length - 1], step};
      }
    }
  }

  function mount(root) {
    if (mounted.has(root)) return mounted.get(root);
    const table = root.querySelector('table');
    const holder = root.querySelector('.charts__data');
    if (!table || !holder) return null;
    const id = `charts-area-${uid += 1}`;
    const type = ['bar', 'pie'].find(name => root.classList.contains(`charts--${name}`)) ?? 'line';
    const view = document.createElement('div');
    view.className = 'charts__view';
    view.setAttribute('aria-hidden', 'true');
    let data, width = 0;

    const style = () => getComputedStyle(root);
    const px = name => parseFloat(style().getPropertyValue(`--charts-${name}`)) || 0;
    const measure = (text, title = false) => {
      const css = style();
      const weight = title ? css.getPropertyValue('--charts-title-font-weight') : css.fontWeight;
      canvas.font = `${weight} ${css.fontSize} ${css.fontFamily}`;
      return canvas.measureText(text).width;
    };
    const format = (value, step) => {
      const digits = step === undefined ? 6 : Math.max(0, (String(step).split('.')[1] ?? '').length);
      const options = {maximumFractionDigits: Math.min(digits, 20), numberingSystem: 'latn'};
      let text;
      try { text = new Intl.NumberFormat(root.closest('[lang]')?.lang || undefined, options).format(value); }
      catch { text = new Intl.NumberFormat(undefined, options).format(value); }
      /* The mark keeps the minus sign in front of the number in right-to-left text. */
      return text.startsWith('-') ? `\u200e${text}` : text;
    };
    const cut = (text, room, title) => {
      if (measure(text, title) <= room) return text;
      const letters = [...text];
      while (letters.length > 1 && measure(`${letters.join('').trim()}…`, title) > room) letters.pop();
      return `${letters.join('').trim()}…`;
    };
    /* A text whose full version stays available as a tooltip when it is cut. */
    const label = (parent, cls, full, room, attrs) => {
      const shown = cut(full, room, cls.startsWith('charts__title'));
      const node = el('text', {class: cls, ...attrs}, parent, shown);
      if (shown !== full) el('title', {}, node, full);
      return node;
    };
    const line = (name, value) => `${name}: ${value === null ? '–' : format(value)}`;

    function legend(names, shown = () => true) {
      if (root.dataset.legend === 'false') return;
      const list = document.createElement('ul');
      list.className = 'charts__legend';
      names.forEach((name, i) => {
        if (!shown(i)) return;
        const item = document.createElement('li');
        item.className = `charts__legend-item charts__series--${i + 1}`;
        const mark = document.createElement('span');
        mark.className = 'charts__mark';
        item.append(mark, name);
        list.append(item);
      });
      view.append(list);
    }

    function drawAxes() {
      const {series, categories, corner} = data;
      const bar = type === 'bar';
      const values = bar
        ? categories.flatMap((_, i) => [1, -1].map(sign => series.reduce((sum, s) => sum + Math.max(0, sign * (s.values[i] ?? 0)), 0) * sign))
        : series.flatMap(s => s.values).filter(value => value !== null);
      const whole = series.every(s => s.values.every(value => value === null || Number.isInteger(value)));
      const scale = axis(whole ? values.map(Math.round) : values.map(value => Number(value.toPrecision(12))));
      const names = scale.ticks.map(tick => format(tick, scale.step));

      const yTitle = root.dataset.yTitle ?? '';
      const xTitle = root.dataset.xTitle === 'false' ? '' : (root.dataset.xTitle || corner);
      const gap = px('tick-gap'), titleSize = px('title-size'), titleGap = px('title-gap');
      const tickWidth = Math.max(px('tick-width'), Math.ceil(Math.max(...names.map(name => measure(name)))));
      const inset = (yTitle ? titleSize + titleGap : 0) + tickWidth + gap;
      const top = px(bar ? 'bar-top' : 'line-top'), plotHeight = px('plot-height'), rest = px(bar ? 'bar-rest' : 'line-rest');
      const chartHeight = top + plotHeight + rest;
      const height = chartHeight + (xTitle ? titleGap + titleSize : 0);
      const plotWidth = Math.max(width - inset, 1);
      const rtl = style().direction === 'rtl';
      /* Distances are counted from the reading start of the plot and mirrored in RTL. */
      const X = distance => rtl ? plotWidth - distance : inset + distance;
      const Y = value => top + (scale.max - value) / (scale.max - scale.min) * plotHeight;
      const zero = Y(0);

      const svg = el('svg', {class: 'charts__plot', width: n(width), height: n(height), viewBox: `0 0 ${n(width)} ${n(height)}`, focusable: 'false'}, view);
      const grid = el('g', {class: 'charts__grid'}, svg);
      const left = Math.min(X(0), X(plotWidth));
      scale.ticks.forEach((tick, i) => {
        const y = Math.floor(Y(tick) + 1e-6) + .5;
        el('line', {class: 'charts__grid-line', x1: n(left), x2: n(left + plotWidth), y1: n(y), y2: n(y)}, grid);
        el('text', {class: 'charts__tick', x: n(X(-gap)), y: n(Y(tick)), 'text-anchor': 'end'}, grid, names[i]);
      });
      if (yTitle) label(svg, 'charts__title charts__title--y', yTitle, chartHeight, {x: 0, y: 0, 'text-anchor': 'middle', transform: `translate(${n(rtl ? width - titleSize / 2 : titleSize / 2)} ${n(chartHeight / 2)}) rotate(-90)`});
      if (xTitle) label(svg, 'charts__title charts__title--x', xTitle, width, {x: n(width / 2), y: n(chartHeight + titleGap + titleSize / 2), 'text-anchor': 'middle'});

      const count = categories.length;
      const band = plotWidth / count;
      const at = i => bar ? band * (i + .5) : count === 1 ? plotWidth / 2 : plotWidth * i / (count - 1);
      if (bar) drawBars(svg, X, Y, zero, at, Math.min(px('bar-width'), band * .8));
      else drawLines(svg, X, Y, zero, at);

      /* Category labels: skip names that would touch, and shorten names only when that shows more of them. */
      const slot = bar || count === 1 ? band : plotWidth / (count - 1);
      const labelGap = px('label-min-gap');
      const longest = Math.min(plotWidth, Math.max(...categories.map(name => measure(name))));
      const short = Math.min(longest, Math.max(slot - labelGap, px('label-min-width')));
      const steps = size => Math.max(1, Math.ceil((size + labelGap) / slot - 1e-6));
      const room = steps(short) < steps(longest) ? short : longest;
      const every = steps(room);
      const labelY = top + plotHeight + px(bar ? 'bar-label-gap' : 'line-label-gap') + px('title-size') / 2;
      const axisLabels = el('g', {class: 'charts__labels'}, svg);
      let end = -Infinity;
      categories.forEach((name, i) => {
        if (i % every) return;
        const size = Math.min(room, measure(name));
        const middle = Math.min(Math.max(at(i), size / 2), plotWidth - size / 2);
        if (middle - size / 2 < end + labelGap / 2) return;
        end = middle + size / 2;
        label(axisLabels, 'charts__label', name, room, {x: n(X(middle)), y: n(labelY), 'text-anchor': 'middle'});
      });

      /* One hover target per category; its tooltip lists every value. */
      const hits = el('g', {class: 'charts__hits'}, svg);
      categories.forEach((name, i) => {
        const from = Math.max(0, at(i) - slot / 2), to = Math.min(plotWidth, at(i) + slot / 2);
        const hit = el('rect', {class: 'charts__hit', x: n(Math.min(X(from), X(to))), y: n(top), width: n(to - from), height: n(plotHeight)}, hits);
        el('title', {}, hit, [name, ...series.map(s => line(s.name, s.values[i]))].join('\n'));
      });
    }

    function drawLines(svg, X, Y, zero, at) {
      const wavy = root.classList.contains('charts--wavy');
      const defs = el('defs', {}, svg);
      const gradient = el('linearGradient', {id, x1: 0, y1: 0, x2: 0, y2: 1, class: 'charts__series--1'}, defs);
      el('stop', {class: 'charts__stop', offset: 0}, gradient);
      el('stop', {class: 'charts__stop charts__stop--end', offset: 1}, gradient);
      const groups = data.series.map((s, k) => {
        const group = el('g', {class: `charts__series--${k + 1}`});
        const parts = [[]];
        s.values.forEach((value, i) => {
          if (value === null) parts.push([]);
          else parts[parts.length - 1].push([X(at(i)), Y(value)]);
        });
        parts.filter(part => part.length).forEach(part => {
          if (part.length === 1) {
            el('circle', {class: 'charts__dot', cx: n(part[0][0]), cy: n(part[0][1]), r: n(px('mark-size') / 2)}, group);
            return;
          }
          const d = part.map(([x, y], i) => {
            if (!i) return `M${n(x)} ${n(y)}`;
            if (!wavy) return `L${n(x)} ${n(y)}`;
            const [x0, y0] = part[i - 1], middle = (x0 + x) / 2;
            return `C${n(middle)} ${n(y0)} ${n(middle)} ${n(y)} ${n(x)} ${n(y)}`;
          }).join('');
          if (k === 0) el('path', {class: 'charts__area', fill: `url(#${id})`, d: `${d}L${n(part[part.length - 1][0])} ${n(zero)}L${n(part[0][0])} ${n(zero)}Z`}, group);
          el('path', {class: 'charts__line', d}, group);
        });
        return group;
      });
      /* Series 1 is drawn first, so its area stays behind the other lines. */
      groups.forEach(group => svg.append(group));
    }

    function drawBars(svg, X, Y, zero, at, size) {
      data.categories.forEach((_, i) => {
        const group = el('g', {class: 'charts__bar'}, svg);
        const x = X(at(i)) - size / 2;
        [1, -1].forEach(sign => {
          let sum = 0;
          const stack = data.series.map((s, k) => {
            const part = Math.max(0, sign * (s.values[i] ?? 0));
            sum += part;
            return {k, part, sum};
          }).filter(item => item.part > 0);
          /* Bars stand on top of the zero line, which is one pixel thick. */
          const base = zero - sign * .5;
          stack.reverse().forEach((item, order) => {
            const y = base - Math.abs(zero - Y(sign * item.sum)) * sign;
            const own = item.part / item.sum * Math.abs(base - y);
            const r = order ? 0 : Math.min(px('bar-radius'), size / 2, own);
            const c = r * .44772;
            const d = r
              ? `M${n(x)} ${n(y + sign * r)}C${n(x)} ${n(y + sign * c)} ${n(x + c)} ${n(y)} ${n(x + r)} ${n(y)}H${n(x + size - r)}C${n(x + size - c)} ${n(y)} ${n(x + size)} ${n(y + sign * c)} ${n(x + size)} ${n(y + sign * r)}V${n(base)}H${n(x)}Z`
              : `M${n(x)} ${n(y)}H${n(x + size)}V${n(base)}H${n(x)}Z`;
            el('path', {class: `charts__segment charts__series--${item.k + 1}`, d}, group);
          });
        });
      });
    }

    function drawPie() {
      const values = data.series[0].values.map(value => value ?? 0);
      const total = values.reduce((sum, value) => sum + value, 0);
      const size = Math.min(px('pie-size'), width), r = size / 2;
      const hole = root.classList.contains('charts--donut') ? r * px('hole') : 0;
      const svg = el('svg', {class: 'charts__pie', width: n(size), height: n(size), viewBox: `0 0 ${n(size)} ${n(size)}`, focusable: 'false'}, view);
      const point = (radius, angle) => `${n(r + radius * Math.cos(angle))} ${n(r - radius * Math.sin(angle))}`;
      const ring = cls => el('path', {class: cls, 'fill-rule': 'evenodd', d: [r, hole].filter(Boolean).map(q => `M${n(r - q)} ${n(r)}A${n(q)} ${n(q)} 0 1 0 ${n(r + q)} ${n(r)}A${n(q)} ${n(q)} 0 1 0 ${n(r - q)} ${n(r)}Z`).join('')}, svg);
      if (!total) { ring('charts__empty-ring'); return; }
      /* Slice 1 ends at six o'clock and the others follow counter-clockwise, as in Figma. */
      let angle = -Math.PI / 2 - values[0] / total * 2 * Math.PI;
      values.forEach((value, i) => {
        if (!value) return;
        const from = angle, sweep = value / total * 2 * Math.PI, to = angle += sweep;
        const cls = `charts__slice charts__series--${i + 1}`;
        const large = sweep > Math.PI ? 1 : 0;
        const slice = value === total ? ring(cls) : el('path', {class: cls, d: `M${point(r, from)}A${n(r)} ${n(r)} 0 ${large} 0 ${point(r, to)}L${hole ? `${point(hole, to)}A${n(hole)} ${n(hole)} 0 ${large} 1 ${point(hole, from)}` : point(0, 0)}Z`}, svg);
        el('title', {}, slice, `${line(data.categories[i], value)} (${format(value / total * 100, .1)}%)`);
      });
    }

    function draw() {
      view.replaceChildren();
      if (type === 'pie') { drawPie(); legend(data.categories, i => data.series[0].values[i] !== null); }
      else { legend(data.series.map(s => s.name)); drawAxes(); }
    }

    function canDraw() {
      const values = data.series.flatMap(s => s.values);
      if (!data.series.length || !values.some(value => value !== null)) return false;
      if ((type === 'pie' ? data.categories : data.series).length > MAX_SERIES) {
        console.warn(`Charts: more than ${MAX_SERIES} series, so the table is shown instead.`, root);
        return false;
      }
      return type !== 'pie' || data.series[0].values.every(value => value === null || value >= 0);
    }

    /* Read the table again and redraw. Without drawable data the table stays visible. */
    function update() {
      data = read(table);
      const ready = canDraw();
      root.classList.toggle('charts--ready', ready);
      root.classList.toggle('charts--no-chart', !ready);
      if (!ready) { view.remove(); width = 0; return; }
      if (!view.isConnected) holder.before(view);
      width = view.clientWidth;
      if (width) draw();
    }

    const instance = {update};
    mounted.set(root, instance);
    update();
    new ResizeObserver(() => {
      if (view.isConnected && view.clientWidth && Math.abs(view.clientWidth - width) >= 1) {
        width = view.clientWidth;
        draw();
      }
    }).observe(root);
    /* Text is measured, so draw again when the web font arrives. */
    if (document.fonts?.status === 'loading') document.fonts.ready.then(() => { if (width) draw(); });
    return instance;
  }

  window.PlatformCharts = {mount};
  const start = () => document.querySelectorAll('[data-charts]').forEach(mount);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
