//! montre=memory.txt
import java.io.IOException;                            // disk problem
import java.nio.file.*;                                // Path, Files, StandardOpenOption
import java.util.List;                                 // a list

public class AgentMemory {                             // the program
    public static void main(String[] args) throws IOException {  // I warn
        Memory monday = new Memory(Path.of("memory.txt"));  // first day
        monday.write("customer", "My name is Amine");  // we speak
        monday.write("assistant", "Hello Amine");      // it replies
        Memory tuesday = new Memory(Path.of("memory.txt"));  // other object, same file
        System.out.println(tuesday.readAll().size() + " messages found");  // nothing is lost
        System.out.println(tuesday.find("name"));      // finds a piece of information
    }                                                  // end of main
}                                                      // end of class AgentMemory

class Memory {                                         // the agent's memory
    private final Path file;                           // where it is stored

    Memory(Path file) {                                // constructor
        this.file = file;                              // keeps the path
    }                                                  // end of Memory

    void write(String author, String text) throws IOException {  // one more message
        // CREATE: creates the file if missing; APPEND: adds at the end
        Files.writeString(file, author + ";" + text + "\n",
                StandardOpenOption.CREATE, StandardOpenOption.APPEND);  // the two options
    }                                                  // end of write

    List<String> readAll() throws IOException {        // the whole memory
        return Files.readAllLines(file);               // one line per message
    }                                                  // end of readAll

    String find(String word) throws IOException {      // the first message with this word
        // or "nothing"
        return readAll().stream().filter(l -> l.contains(word)).findFirst().orElse("nothing");
    }                                                  // end of find
}                                                      // end of class Memory
