use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn sum_slot__contradiction(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        r == ((x + y) % 9);
        r == ((((x + y) % 9) + 1) % 9);
    }
}
