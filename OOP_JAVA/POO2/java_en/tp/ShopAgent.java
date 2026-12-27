//! montre=journal.txt
import java.io.IOException;                             // disk problem
import java.nio.file.*;                                 // Path, Files, StandardOpenOption
import java.util.*;                                     // List, Map

public class ShopAgent {                                // the program
    public static void main(String[] args) {            // start
        Map<String, Integer> stock = Map.of("Bag", 4, "Headset", 0);  // the data
        Tool find = name -> {                           // tool 1: the stock
            if (!stock.containsKey(name)) {             // product not in the catalogue
                throw new ToolException("unknown product: " + name);  // I refuse
            }                                           // end of if
            return stock.get(name) + " in stock";       // the answer
        };                                              // end of the lambda
        // tool 2: the rate
        Tool deliver = city -> city.equals("Alger") ? "400 DA" : "700 DA";
        // the toolbox
        Map<String, Tool> tools = Map.of("stock", find, "delivery", deliver);
        Agent agent = new Agent(tools, Path.of("journal.txt"));  // the agent
        // five questions
        List<String> questions = List.of("stock Bag", "delivery Oran", "stock Bike",
                "dance", "thank you");                  // a missing tool, a polite word
        for (String q : questions) {                    // one by one
            System.out.println(q + " -> " + agent.reply(q));  // question and answer
        }                                               // end of for
    }                                                   // end of main
}                                                       // end of class ShopAgent

interface Tool {                                        // contract of a tool
    String use(String request) throws ToolException;    // it can refuse
}                                                       // end of interface Tool

class ToolException extends Exception {                 // the error of a tool
    ToolException(String message) {                     // constructor
        super(message);                                 // stored by the parent
    }                                                   // end of ToolException
}                                                       // end of class ToolException

sealed interface Decision permits Call, Say { }         // two possible decisions

record Call(String tool, String request) implements Decision { }  // use a tool

record Say(String text) implements Decision { }         // speak

class Agent {                                           // it decides, acts and remembers
    private final Map<String, Tool> tools;              // its toolbox
    private final Path journal;                         // its memory

    Agent(Map<String, Tool> tools, Path journal) {      // constructor
        this.tools = tools;                             // keeps the tools
        this.journal = journal;                         // keeps the path
    }                                                   // end of Agent

    private Decision choose(String question) {          // the simulated brain
        String[] words = question.split(" ");           // cuts at the spaces
        if (question.startsWith("thank")) {             // politeness
            return new Say("You are welcome!");         // it speaks
        }                                               // end of if
        return new Call(words[0], words.length > 1 ? words[1] : "");  // first word: the tool
    }                                                   // end of choose

    String reply(String question) {                     // a question -> an answer
        String answer;                                  // filled below
        try {                                           // a tool can break
            answer = switch (choose(question)) {        // which decision?
                case Say d -> d.text();                 // it speaks
                case Call a -> call(a);                 // it acts
            };                                          // end of switch
        } catch (ToolException e) {                     // the tool refused
            answer = "Sorry, " + e.getMessage();        // polite answer, no crash
        }                                               // end of catch
        write(question + ";" + answer);                 // it remembers
        return answer;                                  // the final answer
    }                                                   // end of reply

    private String call(Call a) throws ToolException {  // uses a tool
        Tool tool = tools.get(a.tool());                // looks up by name
        if (tool == null) {                             // not in the box
            throw new ToolException("I do not have the tool " + a.tool());  // I refuse
        }                                               // end of if
        return tool.use(a.request());                   // the work
    }                                                   // end of call

    private void write(String line) {                   // a line in the journal
        try {                                           // the disk can refuse
            Files.writeString(journal, line + "\n",     // one line
                    // creates or adds at the end
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {                       // journal impossible
            // we continue anyway
            System.out.println("Journal impossible: " + e.getMessage());
        }                                               // end of catch
    }                                                   // end of write
}                                                       // end of class Agent
