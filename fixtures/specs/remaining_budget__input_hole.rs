use djinn::djinn;

djinn! {
    #[requires(0 <= x && x <= 8 && 0 <= y && y <= 8)]
    pub fn remaining_budget__input_hole(x: i32, y: i32) -> r: i32 {
        0 <= r && r <= 8;
        !(x == 4 && y == 4);
        r == (if (x - y) >= 0 { (x - y) } else { 0 });
    }
}
