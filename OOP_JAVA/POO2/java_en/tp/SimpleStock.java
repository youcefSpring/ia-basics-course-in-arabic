import java.util.ArrayList;                              // a list

public class SimpleStock {                               // the program
    public static void main(String[] args) {             // start
        ArrayList<Item> stock = new ArrayList<>();       // the stock
        stock.add(new Item("Bag", 3500, 4));             // 4 bags
        stock.add(new FragileItem("Vase", 2000, 3));     // 3 vases, fragile
        int total = 0;                                   // the sum
        for (Item a : stock) {                           // each item
            System.out.println(a);                       // calls toString()
            total = total + a.value();                   // each one computes in its own way
        }                                                // end of for
        System.out.println("Stock value: " + total + " DA");  // the summary
    }                                                    // end of main
}                                                        // end of class SimpleStock

class Item {                                             // the parent
    private String name;                                 // hidden
    private int price;                                   // hidden
    protected int quantity;                              // the children can see it

    Item(String name, int price, int quantity) {         // constructor
        this.name = name;                                // fills the name
        this.price = price;                              // fills the price
        this.quantity = quantity;                        // fills the quantity
    }                                                    // end of Item

    int value() {                                        // the value in stock
        return price * quantity;                         // price x quantity
    }                                                    // end of value

    @Override                                            // I replace the inherited method
    public String toString() {                           // the text of the object
        return name + ": " + value() + " DA";            // example: Bag: 14000 DA
    }                                                    // end of toString
}                                                        // end of class Item

class FragileItem extends Item {                         // a fragile item IS AN item
    FragileItem(String name, int price, int quantity) {  // constructor
        super(name, price, quantity);                    // the parent fills
    }                                                    // end of FragileItem

    @Override                                            // I replace the inherited method
    int value() {                                        // other calculation
        return super.value() + 100 * quantity;           // + 100 DA of packing per piece
    }                                                    // end of value
}                                                        // end of class FragileItem
