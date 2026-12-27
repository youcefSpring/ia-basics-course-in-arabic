//! capture=clic:+,clic:+,clic:+,clic:-
import java.awt.FlowLayout;                          // one after the other
import java.awt.event.*;                             // ActionListener, ActionEvent
import javax.swing.*;                                // the components

// the window itself listens
public class SharedListener extends JFrame implements ActionListener {
    private final JButton plus = new JButton("+");   // attributes: compared below
    private final JButton minus = new JButton("-");  // second button
    private final JLabel text = new JLabel("0");     // the displayed number
    private int n = 0;                               // the value

    SharedListener() {                               // I prepare it
        super("Quantity");                           // the title
        setLayout(new FlowLayout());                 // one after the other
        plus.addActionListener(this);                // this: the listener is me
        minus.addActionListener(this);               // the SAME listener for both
        add(minus);                                  // on the left
        add(text);                                   // in the middle
        add(plus);                                   // on the right
        setSize(300, 90);                            // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);     // the cross stops everything
    }                                                // end of SharedListener

    @Override                                        // I replace the inherited method
    public void actionPerformed(ActionEvent e) {     // a click, but on which button?
        if (e.getSource() == plus) {                 // getSource: the clicked object
            n++;                                     // +1
        } else if (n > 0) {                          // it is minus, and we do not go below 0
            n--;                                     // -1
        }                                            // end of else
        text.setText("" + n);                        // I update the screen
    }                                                // end of actionPerformed

    public static void main(String[] args) {         // start
        SwingUtilities.invokeLater(() -> new SharedListener().setVisible(true));  // I display
    }                                                // end of main
}                                                    // end of class SharedListener
