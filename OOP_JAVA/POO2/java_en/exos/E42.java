//! capture=texte:0:abc,clic:Predict
import java.awt.FlowLayout;                         // one after the other
import javax.swing.*;                               // the components

public class E42 extends JFrame {                   // predict the sales of a week
    E42() {                                         // I prepare the window
        super("Forecast");                          // the title
        setLayout(new FlowLayout());                // one after the other
        JTextField week = new JTextField(6);        // the input
        JLabel answer = new JLabel("? sales");      // the result
        JButton b = new JButton("Predict");         // the button
        b.addActionListener(e -> {                  // on click
            try {                                   // the input may be wrong
                double d = Double.parseDouble(week.getText());  // text -> real number
                answer.setText((8 + 3.5 * d) + " sales");  // the line of chapter 1
            } catch (NumberFormatException ex) {    // not a number
                answer.setText("Number expected");  // I help
            }                                       // end of catch
        });                                         // end of the listener
        add(new JLabel("Week:"));                   // the label
        add(week);                                  // the input
        add(b);                                     // the button
        add(answer);                                // the answer
        setSize(420, 90);                           // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);    // the cross stops everything
    }                                               // end of E42

    public static void main(String[] args) {        // start
        SwingUtilities.invokeLater(() -> new E42().setVisible(true));  // I display
    }                                               // end of main
}                                                   // end of class E42
