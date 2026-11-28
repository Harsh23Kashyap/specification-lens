use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn priority__contradiction(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        r == (if x >= y { x } else { y });
        r == (((if x >= y { x } else { y }) + 1) % 9);
    }
}
