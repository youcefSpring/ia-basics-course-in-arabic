public class Agents {                         // the program
    public static void main(String[] args) {  // start
        // two different agents in one array
        Agent[] team = { new StockAgent("Stock"), new DeliveryAgent("Delivery") };
        for (Agent a : team) {                // for each agent
            a.chat("My bag?");                // the same question for all
        }                                     // end of for
    }                                         // end of main
}                                             // end of class Agents

abstract class Agent {                        // abstract: we cannot write new Agent()
    protected String name;                    // a normal attribute

    Agent(String name) {                      // a constructor, for the children
        this.name = name;                     // fills the name
    }                                         // end of Agent

    abstract String reply(String question);   // no body: each child MUST write it

    void chat(String question) {              // normal method, with a body
        System.out.println(name + " > " + reply(question));  // uses the child's reply()
    }                                         // end of chat
}                                             // end of class Agent

class StockAgent extends Agent {              // a concrete child
    StockAgent(String name) {                 // its constructor
        super(name);                          // gives the name to the parent
    }                                         // end of StockAgent

    @Override                                 // I replace the inherited method
    String reply(String question) {           // the promised method
        return "4 left";                      // it knows the stock
    }                                         // end of reply
}                                             // end of class StockAgent

class DeliveryAgent extends Agent {           // another child
    DeliveryAgent(String name) {              // its constructor
        super(name);                          // gives the name to the parent
    }                                         // end of DeliveryAgent

    @Override                                 // I replace the inherited method
    String reply(String question) {           // the promised method
        return "in 2 days";                   // it knows the delays
    }                                         // end of reply
}                                             // end of class DeliveryAgent
