import java.util.Map;                                  // name -> tool

public class AgentTools {                              // the program
    public static void main(String[] args) {           // start
        Tool stock = product -> "there are 4 " + product;  // a tool, written as a lambda
        Tool delivery = city -> "700 DA for " + city;  // another tool
        // the toolbox
        Map<String, Tool> tools = Map.of("stock", stock, "delivery", delivery);
        Agent agent = new Agent(new SimulatedBrain(), tools);  // a brain and tools
        System.out.println(agent.reply("Are there bags left?"));  // question 1
        System.out.println(agent.reply("How much to deliver to Oran?"));  // question 2
        System.out.println(agent.reply("Hello"));      // question 3
    }                                                  // end of main
}                                                      // end of class AgentTools

// contract: "I can do a job"
interface Tool {
    String use(String request);                        // only one method: lambda allowed
}                                                      // end of interface Tool

interface Brain {                                      // contract: "I can decide"
    Decision choose(String question);                  // what to do?
}                                                      // end of interface Brain

// sealed: two decisions, not one more
sealed interface Decision permits Call, Say { }

record Call(String tool, String request) implements Decision { }  // "use this tool"

record Say(String text) implements Decision { }        // "answer directly"

// it imitates an AI model with rules
class SimulatedBrain implements Brain {
    @Override                                          // I replace the inherited method
    public Decision choose(String question) {          // the promise
        if (question.contains("left")) {               // about the stock
            return new Call("stock", "bags");          // it chooses the stock tool
        }                                              // end of if
        if (question.contains("deliver")) {            // about delivery
            return new Call("delivery", "Oran");       // it chooses the delivery tool
        }                                              // end of if
        return new Say("Hello! What are you looking for?");  // otherwise, it speaks
    }                                                  // end of choose
}                                                      // end of class SimulatedBrain

class Agent {                                          // brain + tools
    private final Brain brain;                         // who decides
    private final Map<String, Tool> tools;             // who works

    Agent(Brain brain, Map<String, Tool> tools) {      // constructor
        this.brain = brain;                            // keeps the brain
        this.tools = tools;                            // keeps the tools
    }                                                  // end of Agent

    String reply(String question) {                    // a question -> an answer
        return switch (brain.choose(question)) {       // which kind of decision?
            case Say d -> d.text();                    // it speaks: we return its text
            // it wants a tool: we find it by its name, we use it
            case Call a -> a.tool() + ": " + tools.get(a.tool()).use(a.request());
        // the two cases are enough: no default
        };
    }                                                  // end of reply
}                                                      // end of class Agent
