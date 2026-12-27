//! nocompile
public class AbstractError {                  // the program
    public static void main(String[] args) {  // start
        Agent a = new Agent();                // forbidden: the class is abstract
    }                                         // end of main
}                                             // end of class AbstractError

abstract class Agent {                        // an incomplete class
    abstract String reply(String question);   // the empty box
}                                             // end of class Agent
