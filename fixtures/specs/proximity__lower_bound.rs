use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn proximity__lower_bound(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        r >= (8 - (if (x - y) >= 0 { (x - y) } else { -(x - y) }));
    }
}
