//! nocompile
public class CatchOrder {                            // this program is wrong on purpose
    public static void main(String[] args) {         // start
        try {                                        // I try
            System.out.println(9000 / args.length);  // can divide by zero
        } catch (Exception e) {                      // the WIDEST net first
            System.out.println("An error");          // catches everything
        } catch (ArithmeticException e) {            // nothing arrives here any more
            System.out.println("No zero");           // useless code: refused
        }                                            // end of catch
    }                                                // end of main
}                                                    // end of class CatchOrder
