public class Main {
    public static void main(String[] args) {
        int x = 0;

        if (x > 0) {
            System.out.println("Positive");
        } else if (x == 0) {
            System.out.println("Zero");
        } else {
            System.out.println("Negative");
        }

        int age = 20;
        boolean member = false;

        if (age >= 18 && !member) {
            System.out.println("Adult guest");
        }

        if (age < 13 || member) {
            System.out.println("Discount");
        } else {
            System.out.println("Full price");
        }
    }
}