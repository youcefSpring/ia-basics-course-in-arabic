import java.util.ArrayList;                             // a list

public class Messages {                                 // the program
    public static void main(String[] args) {            // start
        ArrayList<Message> queue = new ArrayList<>();   // the queue
        queue.add(new Sms("0550000001", "Bag ready"));  // a text message
        queue.add(new Email("amine@example.dz", "Your invoice"));  // an e-mail
        for (Message m : queue) {                       // each message
            m.send();                                   // each in its own way
            if (m instanceof Urgent u) {                // did it sign Urgent?
                System.out.println("  level " + u.level());  // yes: its level
            }                                           // end of if
        }                                               // end of for
        Filter shortOnes = new Filter() {               // an anonymous class
            @Override                                   // I replace the inherited method
            public boolean keep(Message m) {            // the promised method
                return m.text.length() <= 10;           // 10 letters at most
            }                                           // end of keep
        };                                              // end of the class with no name
        for (Message m : queue) {                       // second pass
            System.out.println(m.text + " -> " + shortOnes.keep(m));  // true or false
        }                                               // end of for
    }                                                   // end of main
}                                                       // end of class Messages

abstract class Message {                                // the shared base
    protected final String address;                     // to whom
    protected final String text;                        // what

    Message(String address, String text) {              // constructor
        this.address = address;                         // fills the address
        this.text = text;                               // fills the text
    }                                                   // end of Message

    abstract String channel();                          // empty box: each child answers

    void send() {                                       // shared method
        System.out.println(channel() + " to " + address + ": " + text);  // uses the empty box
    }                                                   // end of send
}                                                       // end of class Message

interface Urgent {                                      // a contract
    int level();                                        // 1 = very urgent
}                                                       // end of interface Urgent

interface Filter {                                      // another contract
    boolean keep(Message m);                            // do we keep this message?
}                                                       // end of interface Filter

class Sms extends Message implements Urgent {           // a parent AND a contract
    Sms(String address, String text) {                  // constructor
        super(address, text);                           // the parent fills
    }                                                   // end of Sms

    @Override                                           // I replace the inherited method
    String channel() {                                  // fills the empty box
        return "SMS";                                   // the displayed word
    }                                                   // end of mean

    @Override                                           // I replace the inherited method
    public int level() {                                // keeps the promise
        return 1;                                       // very urgent
    }                                                   // end of level
}                                                       // end of class Sms

class Email extends Message {                           // only a parent
    Email(String address, String text) {                // constructor
        super(address, text);                           // the parent fills
    }                                                   // end of Email

    @Override                                           // I replace the inherited method
    String channel() {                                  // fills the empty box
        return "E-mail";                                // the displayed word
    }                                                   // end of mean
}                                                       // end of class Email
