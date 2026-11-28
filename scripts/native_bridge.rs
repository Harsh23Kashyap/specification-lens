use cargo_djinn::smoke::{smoke_run_sources, Bounds, CheckStatus};
use serde_json::{json, Value};
use std::io::{self, Read};
use std::time::Instant;

fn status(s: &CheckStatus) -> Value {
    match s {
        CheckStatus::Ok { note } => json!({"kind": "ok", "note": note}),
        CheckStatus::Problem { what, how_many, examples, conflict_title, conflicts, example_input } => json!({
            "kind": "problem", "what": what, "how_many": how_many, "examples": examples,
            "conflict_title": conflict_title, "conflicts": conflicts, "example_input": example_input
        }),
        CheckStatus::Unsupported(s) => json!({"kind": "unsupported", "note": s}),
        CheckStatus::Inconclusive(s) => json!({"kind": "inconclusive", "note": s}),
        CheckStatus::NotApplicable => json!({"kind": "not_applicable"}),
        CheckStatus::Skipped => json!({"kind": "skipped"}),
    }
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let srcs: Vec<String> = serde_json::from_str(&input).unwrap();
    let bounds = Bounds { max_len: 4, int_bound: 8, max_examples: 20, timeout_ms: 10_000, only: None };
    let start = Instant::now();
    let result = match smoke_run_sources(&srcs, &bounds) {
        Ok(r) => {
            let (incomplete, total) = r.coverage();
            json!({"all_ok": r.all_ok, "incomplete": incomplete, "checks": total,
                "decls": r.decls.iter().map(|d| json!({
                    "name": d.name, "kind": d.kind, "line": d.line, "col": d.col, "file": d.file,
                    "checks": d.checks.iter().map(|c| json!({"label": c.label, "status": status(&c.status)})).collect::<Vec<_>>()
                })).collect::<Vec<_>>()})
        },
        Err((file, error)) => json!({"error": error, "file": file}),
    };
    println!("{}", json!({"report": result, "elapsed_ms": start.elapsed().as_secs_f64() * 1000.0}));
}
