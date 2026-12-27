import java.util.List;                        // a list

public class ModernJava {                     // the program
    public static void main(String[] args) {  // start
        // List.of: a ready-made list
        var products = List.of(new Item("Headset", 3000), new Item("Mouse", 1200));
        for (var a : products) {              // var: Java guesses the type
            // name() and price() are free
            System.out.println(a.name() + ": " + a.price() + " DA");
        }                                     // end of for
        System.out.println(products.get(0));  // toString() is free too
        System.out.println("Oran: " + delivery("Oran") + " DA");  // calls the switch
        // three quotes: a text on several lines
        String instruction = """
            You help the customers of the shop.
            You speak in short sentences.
            """;                              // end of the text block
        System.out.print(instruction);        // shows both lines
    }                                         // end of main

    static int delivery(String city) {        // a city -> a price
        return switch (city) {                // the switch RETURNS a value
            case "Alger", "Blida" -> 400;     // two cities, one answer
            case "Oran" -> 700;               // no break
            default -> 800;                   // all the others
        };                                    // the ; ends the return
    }                                         // end of delivery
}                                             // end of class ModernJava

record Item(String name, int price) { }       // a data class, in one line
