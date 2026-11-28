use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn priority__lower_bound(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        r >= (if x >= y { x } else { y });
    }
}
