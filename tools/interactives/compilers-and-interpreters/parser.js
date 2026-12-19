(() => {
  const React = __R;
  const { useState } = React;

  function tokenize(src) {
    const out = [];
    let i = 0;
    while (i < src.length) {
      const c = src[i];
      if (c === ' ') { i++; continue; }
      if (/[0-9]/.test(c)) {
        let j = i;
        while (j < src.length && /[0-9.]/.test(src[j])) j++;
        out.push({ t: 'num', v: src.slice(i, j) });
        i = j;
        continue;
      }
      if ('+-*/()'.includes(c)) { out.push({ t: c, v: c }); i++; continue; }
      out.push({ t: 'bad', v: c });
      i++;
    }
    return out;
  }

  function parse(tokens) {
    let p = 0;
    function expr() {
      let node = term();
      while (p < tokens.length && (tokens[p].t === '+' || tokens[p].t === '-')) {
        const op = tokens[p++].t;
        node = { op: op, l: node, r: term() };
      }
      return node;
    }
    function term() {
      let node = factor();
      while (p < tokens.length && (tokens[p].t === '*' || tokens[p].t === '/')) {
        const op = tokens[p++].t;
        node = { op: op, l: node, r: factor() };
      }
      return node;
    }
    function factor() {
      const tk = tokens[p];
      if (!tk) return { num: 0 };
      if (tk.t === 'num') { p++; return { num: parseFloat(tk.v) }; }
      if (tk.t === '(') {
        p++;
        const node = expr();
        if (tokens[p] && tokens[p].t === ')') p++;
        return node;
      }
      p++;
      return { num: 0 };
    }
    return expr();
  }

  function evaluate(node) {
    if (node.num !== undefined) return node.num;
    const a = evaluate(node.l), b = evaluate(node.r);
    if (node.op === '+') return a + b;
    if (node.op === '-') return a - b;
    if (node.op === '*') return a * b;
    if (node.op === '/') return b === 0 ? NaN : a / b;
    return NaN;
  }

  function Widget() {
    const [src, setSrc] = useState('2 + 3 * 4');
    const tokens = tokenize(src);
    const tree = parse(tokens);
    const value = evaluate(tree);
    const show = (n, depth) => {
      if (!n) return null;
      const pad = { marginLeft: (depth * 16) + 'px', fontFamily: 'monospace', fontSize: '12px' };
      if (n.num !== undefined) return React.createElement('div', { style: pad }, String(n.num));
      return React.createElement('div', { style: pad },
        React.createElement('div', null, n.op),
        show(n.l, depth + 1),
        show(n.r, depth + 1)
      );
    };
    return React.createElement('div', {
      className: 'cpw',
      style: { border: '1px solid #e3e3e3', borderRadius: '6px', padding: '14px', margin: '28px 0', background: '#fff' }
    },
      React.createElement('p', { style: { fontFamily: 'monospace', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '.04em', color: '#666', margin: '0 0 8px' } },
        'Type an expression. Numbers, + - * / and brackets.'),
      React.createElement('input', {
        value: src,
        onChange: (e) => setSrc(e.target.value),
        style: { width: '100%', boxSizing: 'border-box', fontFamily: 'monospace', fontSize: '14px', padding: '8px', border: '1px solid #ccc', borderRadius: '4px' }
      }),
      React.createElement('div', { style: { display: 'flex', gap: '18px', marginTop: '14px', flexWrap: 'wrap' } },
        React.createElement('div', { style: { flex: '1 1 180px' } },
          React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', textTransform: 'uppercase', color: '#999', marginBottom: '6px' } }, 'tokens'),
          React.createElement('div', { style: { display: 'flex', flexWrap: 'wrap', gap: '4px' } },
            tokens.map((tk, i) => React.createElement('span', {
              key: i,
              style: { fontFamily: 'monospace', fontSize: '12px', padding: '3px 6px', background: '#f4f4f4', borderRadius: '3px' }
            }, tk.v))
          )
        ),
        React.createElement('div', { style: { flex: '1 1 180px' } },
          React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', textTransform: 'uppercase', color: '#999', marginBottom: '6px' } }, 'syntax tree'),
          show(tree, 0)
        ),
        React.createElement('div', { style: { flex: '0 0 auto' } },
          React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '10px', textTransform: 'uppercase', color: '#999', marginBottom: '6px' } }, 'result'),
          React.createElement('div', { style: { fontFamily: 'monospace', fontSize: '20px' } }, isNaN(value) ? '\u2014' : String(value))
        )
      )
    );
  }
  return React.createElement(Widget, {});
})()
