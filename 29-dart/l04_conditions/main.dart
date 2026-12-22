void main() {
  int x = 0;

  if (x > 0) {
    print('Positive');
  } else if (x == 0) {
    print('Zero');
  } else {
    print('Negative');
  }

  int age = 20;
  bool member = false;

  if (age >= 18 && !member) {
    print('Adult guest');
  }

  if (age < 13 || member) {
    print('Discount');
  } else {
    print('Full price');
  }
}
