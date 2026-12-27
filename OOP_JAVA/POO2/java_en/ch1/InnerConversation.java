import java.util.ArrayList;                            // a list

public class InnerConversation {                       // the program
    public static void main(String[] args) {           // start
        Conversation c = new Conversation("Amine");    // a chat
        c.add("customer", "Is the headset there?");    // a message
        c.add("assistant", "Yes, there are 2 left.");  // another one
        c.display();                                   // shows everything
    }                                                  // end of main
}                                                      // end of class

class Conversation {                                   // the outer class
    private String client;                             // private, but Message can see it
    private ArrayList<Message> messages = new ArrayList<>();  // the memory of the chat

    Conversation(String client) {                      // constructor
        this.client = client;                          // fills the customer
    }                                                  // end of Conversation

    void add(String author, String text) {             // one more message
        messages.add(new Message(author, text));       // makes an inner object
    }                                                  // end of add

    void display() {                                   // shows the chat
        for (Message m : messages) {                   // each message
            m.display();                               // displays itself
        }                                              // end of for
    }                                                  // end of display

    // INNER class: hidden in Conversation
    private class Message {
        String author;                                 // customer or assistant
        String text;                                   // what is said

        Message(String author, String text) {          // constructor
            this.author = author;                      // fills the author
            this.text = text;                          // fills the text
        }                                              // end of Message

        // uses client, private, from the conversation around it
        void display() {
            System.out.println("[" + client + "] " + author + ": " + text);  // one line
        }                                              // end of display
    }                                                  // end of class Message
}                                                      // end of class Conversation
