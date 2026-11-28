(() => {
  const $ = (id) => document.getElementById(id);
  const state = { family: "priority", variant: "two_choices", x: 0, y: 0 };
  let data;
  let animations = [];
  let forkObserver;
  const descriptions = {
    complete: "The output equals the authored function at every legal input.",
    lower_bound:
      "The output must be at least the function value. An upper bound of eight still applies.",
    two_choices:
      "Either the function value or its next value modulo nine is permitted.",
    missing_else:
      "Only positive x is constrained. At x=0, every bounded output remains possible.",
    input_hole:
      "Exactly one legal input, x=4 and y=4, has no permitted output.",
    contradiction: "The output must equal two distinct values at once.",
    vacuous:
      "The precondition asks for a negative x inside a nonnegative input domain.",
    different_intent:
      "A single total answer is specified, but it differs from the separately authored intention.",
  };

  function current() {
    return data.cases.find((c) => c.id === `${state.family}__${state.variant}`);
  }

  function node(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    return element;
  }

  function inputView() {
    const item = current();
    const row = item.oracle.rows.find(
      (r) => r.x === state.x && r.y === state.y,
    );
    $("input-x").value = state.x;
    $("input-y").value = state.y;
    $("x-value").value = state.x;
    $("y-value").value = state.y;
    $("input-coordinate").textContent = `x=${state.x}, y=${state.y}`;
    const graph = $("output-graph");
    graph.replaceChildren();
    const terminals = node("div", "output-terminal-row");
    terminals.setAttribute("aria-hidden", "true");
    for (let r = 0; r <= 8; r++) {
      terminals.append(
        node(
          "span",
          `output-terminal${row.outputs?.includes(r) ? " allowed" : ""}`,
          r,
        ),
      );
    }
    graph.append(terminals);
    const count = row.outputs?.length;
    const sentence =
      row.outputs === null
        ? "This input is outside the legal domain."
        : count === 0
          ? "Legal input. No permitted output."
          : count === 1
            ? `One permitted output: ${row.outputs[0]}.`
            : `${count} permitted outputs: ${row.outputs.join(", ")}.`;
    $("output-status").textContent = sentence;
    $("intention-note").textContent =
      row.outputs === null
        ? "The native tool reports an infeasible precondition; its other checks are skipped."
        : state.variant === "different_intent"
          ? `The authored intention is ${row.intended}. Uniqueness alone does not establish intended behavior.`
          : `Separately authored intention at this input: ${row.intended}. The contract controls what is permitted.`;
    const map = $("heatmap");
    map.replaceChildren();
    for (let y = 8; y >= 0; y--) {
      for (let x = 0; x <= 8; x++) {
        const values = item.oracle.rows.find(
          (r) => r.x === x && r.y === y,
        ).outputs;
        const kind =
          values === null
            ? "empty"
            : values.length === 0
              ? "zero"
              : values.length === 1
                ? "one"
                : "many";
        map.append(
          node(
            "span",
            `map-cell ${kind}${x === state.x && y === state.y ? " selected" : ""}`,
            values === null ? "–" : values.length,
          ),
        );
      }
    }
  }

  function contractView() {
    const item = current();
    for (const button of document.querySelectorAll("[data-family]")) {
      button.setAttribute(
        "aria-pressed",
        String(button.dataset.family === state.family),
      );
    }
    $("variant").value = state.variant;
    $("variant-description").textContent = descriptions[state.variant];
    const oracle = item.oracle;
    let title, note, symbol;
    if (!oracle.pre_feasible) {
      [title, note, symbol] = [
        "Empty legal domain",
        "No legal input satisfies the precondition. The native tool reports an incomplete check.",
        "∅",
      ];
    } else if (!oracle.exists) {
      [title, note, symbol] = [
        "An input has no output",
        oracle.consistent
          ? "Native existence check found the input hole. Move to x=4, y=4 to inspect it."
          : "The native checker found a contradiction and missing outputs.",
        "0",
      ];
    } else if (!oracle.unique) {
      [title, note, symbol] = [
        "Ambiguous specification",
        "The native unambiguity check found two outputs at the same legal input.",
        "2+",
      ];
    } else {
      [title, note, symbol] = [
        "One output per legal input",
        state.variant === "different_intent"
          ? "The bounded checks pass, yet the specified answer differs from the authored intention."
          : "The bounded native checks found no counterexample. Implementation verification was outside this experiment.",
        "1",
      ];
    }
    $("verdict-title").textContent = title;
    $("verdict-note").textContent = note;
    $("verdict-symbol").textContent = symbol;
    $("native-witness").disabled = !item.native_best;
    $("minimum-witness").disabled = item.extension.status !== "optimal";
    const format = (w) => `(x=${w[0]}, y=${w[1]}; outputs ${w[2]}, ${w[3]})`;
    $("witness-note").textContent = item.native_best
      ? `Best native displayed witness ${format(item.native_best)}, cost ${item.native_best.reduce((a, b) => a + b, 0)}. Canonical ${format(item.extension.witness)}, cost ${item.extension.cost}. Added search: ${item.extension.elapsed_ms.toFixed(1)}ms.`
      : "No ambiguity witness is available for this contract. The map and exact relation still show its behavior.";
    $("compare-complete").disabled = state.variant === "complete";
    $("source-title").textContent = `${item.title} / ${item.variant_label}`;
    $("source-code").textContent = item.source;
    $("native-report").textContent = JSON.stringify(item.native, null, 2);
    const table = $("relation-table");
    table.replaceChildren();
    for (const row of item.oracle.rows) {
      const tr = node("tr");
      tr.append(
        node("td", "", row.x),
        node("td", "", row.y),
        node(
          "td",
          "",
          row.outputs === null
            ? "Illegal input"
            : row.outputs.length
              ? row.outputs.join(", ")
              : "No output",
        ),
        node("td", "", row.intended),
      );
      table.append(tr);
    }
    inputView();
  }

  function finishMotion(message = "Explanation complete") {
    animations.forEach((a) => a.cancel());
    animations = [];
    if ($("pause")) {
      $("pause").disabled = true;
      $("pause").textContent = "Pause";
      $("motion-status").textContent = message;
    }
  }

  function replay() {
    finishMotion();
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      $("motion-status").textContent = "Reduced motion: static explanation";
      return;
    }
    const frame = [
      { transform: "translate(0,0)", opacity: 0 },
      { transform: "translate(150px,0)", opacity: 1, offset: 0.45 },
      { transform: "translate(378px,-96px)", opacity: 0 },
    ];
    const other = frame.map((v) => ({
      ...v,
      transform: v.transform.replace("-96px", "96px"),
    }));
    animations = [
      $("packet-a").animate(frame, {
        duration: 2000,
        easing: "cubic-bezier(.22,1,.36,1)",
      }),
      $("packet-b").animate(other, {
        duration: 2000,
        easing: "cubic-bezier(.22,1,.36,1)",
      }),
    ];
    $("pause").disabled = false;
    $("motion-status").textContent = "Following one input to two outputs";
    Promise.all(animations.map((a) => a.finished))
      .then(() => finishMotion())
      .catch(() => {});
  }

  function initSurface() {
    const dark = localStorage.getItem("specification-lens-theme") === "dark";
    document.body.dataset.theme = dark ? "dark" : "light";
    $("theme-toggle").setAttribute("aria-pressed", String(dark));
    $("theme-toggle").textContent = dark ? "Light theme" : "Dark theme";
    $("native-witness").setAttribute("aria-describedby", "witness-note");
    $("minimum-witness").setAttribute("aria-describedby", "witness-note");
    if (data) {
      $("data-status").hidden = true;
      $("desk").hidden = false;
      contractView();
    }
    forkObserver?.disconnect();
    forkObserver = new IntersectionObserver((entries) => {
      if (!entries[0].isIntersecting)
        finishMotion("Explanation paused offscreen");
    });
    forkObserver.observe($("fork"));
  }

  async function load() {
    $("data-status").hidden = false;
    $("data-status").textContent = "Loading recorded contracts…";
    try {
      const response = await fetch("data.json");
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      data = await response.json();
      if (data.cases.length !== 48) throw new Error("Incomplete result bundle");
      initSurface();
    } catch {
      const box = $("data-status");
      box.replaceChildren(
        node(
          "p",
          "",
          "The recorded contracts could not load. Check your connection, then reload the data.",
        ),
      );
      const retry = node("button", "", "Reload data");
      retry.id = "retry-data";
      box.append(retry);
    }
  }

  document.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    if (button.dataset.family) {
      state.family = button.dataset.family;
      contractView();
    } else if (
      button.id === "native-witness" ||
      button.id === "minimum-witness"
    ) {
      const witness =
        button.id === "native-witness"
          ? current().native_best
          : current().extension.witness;
      if (witness) {
        [state.x, state.y] = witness;
        inputView();
      }
    } else if (button.id === "compare-complete") {
      state.variant = "complete";
      contractView();
      $("variant").focus();
    } else if (button.id === "theme-toggle") {
      const dark = document.body.dataset.theme !== "dark";
      localStorage.setItem("specification-lens-theme", dark ? "dark" : "light");
      document.body.dataset.theme = dark ? "dark" : "light";
      button.textContent = dark ? "Light theme" : "Dark theme";
      button.setAttribute("aria-pressed", String(dark));
    } else if (button.id === "retry-data") load();
    else if (button.id === "replay") replay();
    else if (button.id === "pause") {
      const paused = animations[0]?.playState === "paused";
      animations.forEach((a) => (paused ? a.play() : a.pause()));
      button.textContent = paused ? "Pause" : "Continue";
      $("motion-status").textContent = paused
        ? "Following one input to two outputs"
        : "Explanation paused";
    }
  });
  document.addEventListener("change", (event) => {
    if (event.target.id === "variant") {
      state.variant = event.target.value;
      contractView();
    }
  });
  document.addEventListener("input", (event) => {
    if (event.target.id === "input-x" || event.target.id === "input-y") {
      state[event.target.id === "input-x" ? "x" : "y"] = Number(
        event.target.value,
      );
      inputView();
    }
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) finishMotion("Explanation stopped while hidden");
  });
  document.addEventListener("ui-content-restored", initSurface);
  function scaleView() {
    const scale = Number(
      getComputedStyle(document.documentElement).getPropertyValue(
        "--font-scale",
      ) || 1,
    );
    document.body.dataset.largeType = String(scale >= 1.5);
  }
  document.addEventListener("ui-font-scale", scaleView);
  scaleView();
  initSurface();
  load();
})();
