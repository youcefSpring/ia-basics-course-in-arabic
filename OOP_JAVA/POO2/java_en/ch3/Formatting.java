public class Formatting {                            // the program
    public static void main(String[] args) {         // start
        System.out.printf("|%-10s|%8s|%n", "Item", "Price");  // the headings
        System.out.printf("|%-10s|%8d|%n", "Mouse", 1200);  // %d: an integer
        // same widths: straight columns
        System.out.printf("|%-10s|%8d|%n", "Headset", 3000);
        // %.2f: 2 digits after the point
        System.out.printf("Average: %.2f DA%n", 6400 / 3.0);
        System.out.printf("Discount: %d%%%n", 15);   // %%: the % sign
        String code = String.format("CMD-%04d", 7);  // same job, into a text
        System.out.println(code);                    // 7 becomes 0007
    }                                                // end of main
}                                                    // end of class Formatting
