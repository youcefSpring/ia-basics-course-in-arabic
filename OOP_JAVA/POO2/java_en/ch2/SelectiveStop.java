public class SelectiveStop {                          // the program
    public static void main(String[] args) {          // start
        String[] lines = { "1200", "free", "800", "-50", "300" };  // prices to add up
        int total = 0;                                // the sum
        for (String l : lines) {                      // each line
            try {                                     // the try is INSIDE the loop
                int price = Integer.parseInt(l);      // can throw NumberFormatException
                if (price < 0) {                      // a negative price is serious
                    throw new IllegalArgumentException("negative price " + price);  // I throw
                }                                     // end of if
                total = total + price;                // I add
            } catch (NumberFormatException e) {       // small error: I ignore the line
                System.out.println("Ignored: " + l);  // and the loop continues
            } catch (IllegalArgumentException e) {    // serious error
                System.out.println("Stop: " + e.getMessage());  // I explain
                break;                                // I leave the loop
            }                                         // end of catch
        }                                             // end of for
        System.out.println("Total: " + total);        // 1200 + 800
    }                                                 // end of main
}                                                     // end of class SelectiveStop
