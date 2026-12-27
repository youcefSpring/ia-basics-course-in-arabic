public class SeveralCatches {                            // the program
    public static void main(String[] args) {             // start
        String[] inputs = { "3", "zero", "0", null };    // four customers type
        for (int i = 0; i <= inputs.length; i++) {       // <=: one box too many, on purpose
            test(inputs, i);                             // one try per turn
        }                                                // end of for
    }                                                    // end of main

    static void test(String[] inputs, int i) {           // can break in 4 ways
        try {                                            // I try
            int n = Integer.parseInt(inputs[i].trim());  // text -> integer
            System.out.println("Average cart: " + 9000 / n);  // division
        } catch (NumberFormatException e) {              // the text is not a number
            System.out.println("Type a number");         // answer 1
        } catch (ArithmeticException e) {                // division by zero
            System.out.println("No zero");               // answer 2
        // two types, 1 answer
        } catch (NullPointerException | ArrayIndexOutOfBoundsException e) {
            // answer 3
            System.out.println("Nothing to read (" + e.getClass().getSimpleName() + ")");
        }                                                // end of catch
    }                                                    // end of test
}                                                        // end of class SeveralCatches
