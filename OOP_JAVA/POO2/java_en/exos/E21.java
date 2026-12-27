// the first valid value of a column
public class E21 {
    public static void main(String[] args) {          // start
        String[] column = { "NA", "", "21" };         // NA = missing value
        int quantity = -1;                            // not found yet
        for (String s : column) {                     // each value
            try {                                     // can break
                quantity = Integer.parseInt(s);       // text -> integer
                break;                                // it worked: I leave the loop
            } catch (NumberFormatException e) {       // failed
                System.out.println("[" + s + "] ignored");  // I explain, and I start again
            }                                         // end of catch
        }                                             // end of for
        System.out.println("Quantity: " + quantity);  // the result
    }                                                 // end of main
}                                                     // end of class E21
