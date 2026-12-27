import java.util.List;                              // a list

public class CarefulAgent {                         // the program
    public static void main(String[] args) {        // start
        // the agent's plan
        List<String> plan = List.of("stock", "weather", "delivery", "refund", "stock");
        for (String tool : plan) {                  // step by step
            try {                                   // the net is INSIDE the loop
                System.out.println(tool + ": " + use(tool));  // can break
            } catch (UnknownToolException e) {      // small error
                System.out.println(tool + ": ignored, " + e.getMessage());  // we continue
            } catch (ForbiddenActionException e) {  // serious error
                System.out.println(tool + ": STOP, " + e.getMessage());  // I explain
                break;                              // the agent stops
            }                                       // end of catch
        }                                           // end of for
    }                                               // end of main

    // I warn: two possible errors
    static String use(String name) throws UnknownToolException, ForbiddenActionException {
        return switch (name) {                      // which tool?
            case "stock" -> "4 bags left";          // no danger
            case "delivery" -> "700 DA";            // no danger
            // money!
            case "refund" -> throw new ForbiddenActionException("a human must approve");
            default -> throw new UnknownToolException("this tool does not exist");  // invented
        };                                          // end of return
    }                                               // end of use
}                                                   // end of class CarefulAgent

class UnknownToolException extends Exception {      // small error
    UnknownToolException(String message) {          // constructor
        super(message);                             // stored by the parent
    }                                               // end of UnknownToolException
}                                                   // end of class

class ForbiddenActionException extends Exception {  // serious error
    ForbiddenActionException(String message) {      // constructor
        super(message);                             // stored by the parent
    }                                               // end of ForbiddenActionException
}                                                   // end of class
