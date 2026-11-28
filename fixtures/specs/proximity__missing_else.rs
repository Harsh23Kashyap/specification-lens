use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn proximity__missing_else(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        if x > 0 { r == (8 - (if (x - y) >= 0 { (x - y) } else { -(x - y) })); }
    }
}
