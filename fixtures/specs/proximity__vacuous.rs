use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    #[requires(x < 0)]
    pub fn proximity__vacuous(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        r == (8 - (if (x - y) >= 0 { (x - y) } else { -(x - y) }));
    }
}
