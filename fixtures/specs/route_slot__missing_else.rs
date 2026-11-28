use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn route_slot__missing_else(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        if x > 0 { r == ((((2 * x) + (3 * y)) + 6) % 9); }
    }
}
