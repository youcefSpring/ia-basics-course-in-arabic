public class Resource {                         // the program
    public static void main(String[] args) {    // start
        try (Session s = new Session()) {       // opened here, closed alone at the end
            s.ask(500);                         // it works
            s.ask(9000);                        // it breaks
        } catch (IllegalStateException e) {     // after the closing
            System.out.println("Error: " + e.getMessage());  // I explain
        }                                       // end of catch
    }                                           // end of main
}                                               // end of class Resource

class Session implements AutoCloseable {        // contract: "I can close myself"
    // allowed tokens (a token = a piece of a word)
    private int budget = 2000;

    Session() {                                 // constructor
        System.out.println("Session open");     // we start
    }                                           // end of Session

    void ask(int tokens) {                      // a question to the AI model
        if (tokens > budget) {                  // too expensive
            throw new IllegalStateException("budget exceeded");  // refuses
        }                                       // end of if
        budget = budget - tokens;               // removes from the budget
        System.out.println("Left: " + budget);  // confirms
    }                                           // end of ask

    @Override                                   // I replace the inherited method
    public void close() {                       // called automatically
        System.out.println("Session closed");   // we tidy up
    }                                           // end of close
}                                               // end of class Session
