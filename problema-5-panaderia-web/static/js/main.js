function adjustQty(id, change) {
    const input = document.getElementById(id);
    if (input) {
        let value = parseInt(input.value) || 0;
        value += change;
        if (value < 0) {
            value = 0;
        }
        input.value = value;
    }
}
