import java.util.ArrayList;                              // a list that grows

public class InheritanceRecap {                          // the program
    public static void main(String[] args) {             // start
        ArrayList<Assistant> team = new ArrayList<>();   // a list of assistants
        team.add(new Assistant("Front desk"));           // a simple assistant
        team.add(new SalesAssistant("Seller", "Bag"));   // a seller IS an assistant
        for (Assistant a : team) {                       // for each assistant
            System.out.println(a.reply());               // each one replies in its own way
        }                                                // end of for
    }                                                    // end of main
}                                                        // end of class InheritanceRecap

class Assistant {                                        // the parent class
    // protected: the children see it too
    protected String name;

    Assistant(String name) {                             // constructor
        this.name = name;                                // fills the name
    }                                                    // end of Assistant

    String reply() {                                     // the basic answer
        return name + ": hello!";                        // example: Front desk: hello!
    }                                                    // end of reply
}                                                        // end of class Assistant

class SalesAssistant extends Assistant {                 // the child class
    private String advice;                               // what it adds

    SalesAssistant(String name, String advice) {         // constructor of the child
        super(name);                                     // first calls the parent's one
        this.advice = advice;                            // then fills the rest
    }                                                    // end of SalesAssistant

    @Override                                            // I replace the inherited method
    String reply() {                                     // same name, other answer
        return super.reply() + " I suggest: " + advice;  // the parent + the advice
    }                                                    // end of reply
}                                                        // end of class SalesAssistant
