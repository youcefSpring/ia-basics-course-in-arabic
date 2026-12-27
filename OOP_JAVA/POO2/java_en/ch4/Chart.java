//! fenetre=ChartWindow capture=
import java.awt.*;                                     // Graphics, Color
import javax.swing.*;                                  // the components

public class Chart extends JPanel {                    // a panel that I draw myself
    private final String[] names = { "Home", "Fashion", "Tech" };  // the categories
    private final int[] totals = { 800, 8000, 4200 };  // the totals of chapter 3

    @Override                                          // I replace the inherited method
    protected void paintComponent(Graphics g) {        // Java calls it when it must draw
        super.paintComponent(g);                       // first the background
        for (int i = 0; i < totals.length; i++) {      // one bar per category
            int height = totals[i] / 80;               // 80 DA = 1 pixel
            int x = 30 + 90 * i;                       // one bar every 90 pixels
            g.setColor(new Color(0x6b4a96));           // purple
            g.fillRect(x, 125 - height, 50, height);   // x, top, width, height
            g.setColor(Color.BLACK);                   // black
            g.drawString(names[i], x, 142);            // the name, below
            g.drawString("" + totals[i], x, 120 - height);  // the value, above
        }                                              // end of for
    }                                                  // end of paintComponent

    public static void main(String[] args) {           // start
        SwingUtilities.invokeLater(() -> new ChartWindow().setVisible(true));  // I display
    }                                                  // end of main
}                                                      // end of class Chart

class ChartWindow extends JFrame {                     // the window that shows the panel
    ChartWindow() {                                    // I prepare it
        super("Sales by category (DA)");               // the title
        add(new Chart());                              // in the centre
        setSize(310, 190);                             // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);       // the cross stops everything
    }                                                  // end of ChartWindow
}                                                      // end of class ChartWindow
