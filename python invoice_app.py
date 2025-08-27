import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from datetime import datetime, timedelta
import json
import os

class InvoiceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("InvoiceFlow - Python Edition")
        self.root.geometry("1100x750")
        self.root.configure(bg="#f8f9fa")
        
        # Initialize variables
        self.items = []
        self.invoice_number = 1
        self.load_settings()
        
        self.setup_ui()
        
    def load_settings(self):
        # Try to load saved settings
        try:
            if os.path.exists("invoice_settings.json"):
                with open("invoice_settings.json", "r") as f:
                    settings = json.load(f)
                    self.invoice_number = settings.get("last_invoice_number", 1)
        except:
            self.invoice_number = 1
    
    def save_settings(self):
        # Save current settings
        settings = {
            "last_invoice_number": self.invoice_number
        }
        with open("invoice_settings.json", "w") as f:
            json.dump(settings, f)
    
    def setup_ui(self):
        # Create main frames
        header_frame = tk.Frame(self.root, bg="#4f46e5", height=80)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        main_frame = tk.Frame(self.root, bg="#f8f9fa")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header content
        title_label = tk.Label(header_frame, text="InvoiceFlow", font=("Arial", 24, "bold"), 
                              fg="white", bg="#4f46e5")
        title_label.pack(side=tk.LEFT, padx=20, pady=20)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create frames for each tab
        create_frame = tk.Frame(notebook, bg="#f8f9fa")
        history_frame = tk.Frame(notebook, bg="#f8f9fa")
        
        notebook.add(create_frame, text="Create Invoice")
        notebook.add(history_frame, text="Invoice History")
        
        self.setup_create_tab(create_frame)
        self.setup_history_tab(history_frame)
    
    def setup_create_tab(self, parent):
        # Left side - Company and Client info
        left_frame = tk.Frame(parent, bg="#f8f9fa")
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Company info
        company_frame = tk.LabelFrame(left_frame, text="Your Company Info", font=("Arial", 12, "bold"),
                                     bg="#f8f9fa", padx=10, pady=10)
        company_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(company_frame, text="Company Name", bg="#f8f9fa").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.company_name = tk.Entry(company_frame, width=30)
        self.company_name.grid(row=0, column=1, pady=2, padx=(5, 0))
        
        tk.Label(company_frame, text="Address", bg="#f8f9fa").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.company_address = tk.Entry(company_frame, width=30)
        self.company_address.grid(row=1, column=1, pady=2, padx=(5, 0))
        
        tk.Label(company_frame, text="City, State, ZIP", bg="#f8f9fa").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.company_city = tk.Entry(company_frame, width=30)
        self.company_city.grid(row=2, column=1, pady=2, padx=(5, 0))
        
        tk.Label(company_frame, text="Email", bg="#f8f9fa").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.company_email = tk.Entry(company_frame, width=30)
        self.company_email.grid(row=3, column=1, pady=2, padx=(5, 0))
        
        tk.Label(company_frame, text="Phone", bg="#f8f9fa").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.company_phone = tk.Entry(company_frame, width=30)
        self.company_phone.grid(row=4, column=1, pady=2, padx=(5, 0))
        
        # Client info
        client_frame = tk.LabelFrame(left_frame, text="Client Information", font=("Arial", 12, "bold"),
                                    bg="#f8f9fa", padx=10, pady=10)
        client_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(client_frame, text="Client Name", bg="#f8f9fa").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.client_name = tk.Entry(client_frame, width=30)
        self.client_name.grid(row=0, column=1, pady=2, padx=(5, 0))
        
        tk.Label(client_frame, text="Address", bg="#f8f9fa").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.client_address = tk.Entry(client_frame, width=30)
        self.client_address.grid(row=1, column=1, pady=2, padx=(5, 0))
        
        tk.Label(client_frame, text="City, State, ZIP", bg="#f8f9fa").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.client_city = tk.Entry(client_frame, width=30)
        self.client_city.grid(row=2, column=1, pady=2, padx=(5, 0))
        
        tk.Label(client_frame, text="Email", bg="#f8f9fa").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.client_email = tk.Entry(client_frame, width=30)
        self.client_email.grid(row=3, column=1, pady=2, padx=(5, 0))
        
        tk.Label(client_frame, text="Phone", bg="#f8f9fa").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.client_phone = tk.Entry(client_frame, width=30)
        self.client_phone.grid(row=4, column=1, pady=2, padx=(5, 0))
        
        # Right side - Invoice details and items
        right_frame = tk.Frame(parent, bg="#f8f9fa")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Invoice details
        details_frame = tk.Frame(right_frame, bg="#f8f9fa")
        details_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(details_frame, text="Invoice #:", bg="#f8f9fa").pack(side=tk.LEFT)
        self.invoice_num = tk.Entry(details_frame, width=10)
        self.invoice_num.insert(0, str(self.invoice_number))
        self.invoice_num.pack(side=tk.LEFT, padx=(5, 20))
        
        tk.Label(details_frame, text="Date:", bg="#f8f9fa").pack(side=tk.LEFT)
        self.invoice_date = tk.Entry(details_frame, width=12)
        self.invoice_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.invoice_date.pack(side=tk.LEFT, padx=(5, 20))
        
        tk.Label(details_frame, text="Due Date:", bg="#f8f9fa").pack(side=tk.LEFT)
        self.due_date = tk.Entry(details_frame, width=12)
        self.due_date.insert(0, (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"))
        self.due_date.pack(side=tk.LEFT, padx=(5, 20))
        
        tk.Label(details_frame, text="P.O. #:", bg="#f8f9fa").pack(side=tk.LEFT)
        self.po_number = tk.Entry(details_frame, width=12)
        self.po_number.pack(side=tk.LEFT, padx=(5, 0))
        
        # Items table
        table_frame = tk.Frame(right_frame)
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        columns = ("description", "quantity", "price", "total")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=8)
        
        self.tree.heading("description", text="Description")
        self.tree.heading("quantity", text="Qty")
        self.tree.heading("price", text="Unit Price")
        self.tree.heading("total", text="Total")
        
        self.tree.column("description", width=300)
        self.tree.column("quantity", width=80, anchor=tk.CENTER)
        self.tree.column("price", width=100, anchor=tk.E)
        self.tree.column("total", width=100, anchor=tk.E)
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add item form
        add_frame = tk.Frame(right_frame, bg="#f8f9fa")
        add_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(add_frame, text="Description:", bg="#f8f9fa").grid(row=0, column=0, padx=(0, 5))
        self.item_desc = tk.Entry(add_frame, width=30)
        self.item_desc.grid(row=0, column=1, padx=(0, 10))
        
        tk.Label(add_frame, text="Qty:", bg="#f8f9fa").grid(row=0, column=2, padx=(0, 5))
        self.item_qty = tk.Entry(add_frame, width=8)
        self.item_qty.grid(row=0, column=3, padx=(0, 10))
        
        tk.Label(add_frame, text="Unit Price:", bg="#f8f9fa").grid(row=0, column=4, padx=(0, 5))
        self.item_price = tk.Entry(add_frame, width=10)
        self.item_price.grid(row=0, column=5, padx=(0, 10))
        
        add_btn = tk.Button(add_frame, text="Add Item", command=self.add_item, bg="#4f46e5", fg="white")
        add_btn.grid(row=0, column=6, padx=(10, 0))
        
        # Summary and buttons
        summary_frame = tk.Frame(right_frame, bg="#f8f9fa")
        summary_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(summary_frame, text="Subtotal:", bg="#f8f9fa").grid(row=0, column=0, sticky=tk.E)
        self.subtotal_var = tk.StringVar(value="$0.00")
        tk.Label(summary_frame, textvariable=self.subtotal_var, bg="#f8f9fa", font=("Arial", 10)).grid(row=0, column=1, padx=(5, 20))
        
        tk.Label(summary_frame, text="Tax (%):", bg="#f8f9fa").grid(row=0, column=2, sticky=tk.E)
        self.tax_percent = tk.Entry(summary_frame, width=5)
        self.tax_percent.insert(0, "0")
        self.tax_percent.grid(row=0, column=3, padx=(5, 0))
        
        tk.Label(summary_frame, text="Tax Amount:", bg="#f8f9fa").grid(row=0, column=4, sticky=tk.E, padx=(20, 0))
        self.tax_amount_var = tk.StringVar(value="$0.00")
        tk.Label(summary_frame, textvariable=self.tax_amount_var, bg="#f8f9fa", font=("Arial", 10)).grid(row=0, column=5, padx=(5, 20))
        
        tk.Label(summary_frame, text="Discount (%):", bg="#f8f9fa").grid(row=1, column=0, sticky=tk.E, pady=(5, 0))
        self.discount_percent = tk.Entry(summary_frame, width=5)
        self.discount_percent.insert(0, "0")
        self.discount_percent.grid(row=1, column=1, padx=(5, 0), pady=(5, 0))
        
        tk.Label(summary_frame, text="Discount Amount:", bg="#f8f9fa").grid(row=1, column=2, sticky=tk.E, pady=(5, 0))
        self.discount_amount_var = tk.StringVar(value="$0.00")
        tk.Label(summary_frame, textvariable=self.discount_amount_var, bg="#f8f9fa", font=("Arial", 10)).grid(row=1, column=3, padx=(5, 20), pady=(5, 0))
        
        tk.Label(summary_frame, text="Total:", bg="#f8f9fa", font=("Arial", 12, "bold")).grid(row=1, column=4, sticky=tk.E, padx=(20, 0), pady=(5, 0))
        self.total_var = tk.StringVar(value="$0.00")
        tk.Label(summary_frame, textvariable=self.total_var, bg="#f8f9fa", font=("Arial", 12, "bold")).grid(row=1, column=5, padx=(5, 0), pady=(5, 0))
        
        # Buttons frame
        buttons_frame = tk.Frame(right_frame, bg="#f8f9fa")
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        tk.Button(buttons_frame, text="Calculate", command=self.calculate_totals, bg="#10b981", fg="white").pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(buttons_frame, text="Save Invoice", command=self.save_invoice, bg="#3b82f6", fg="white").pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(buttons_frame, text="Preview", command=self.preview_invoice, bg="#f59e0b", fg="white").pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(buttons_frame, text="New Invoice", command=self.new_invoice, bg="#4f46e5", fg="white").pack(side=tk.LEFT)
    
    def setup_history_tab(self, parent):
        # Placeholder for history tab
        label = tk.Label(parent, text="Invoice History will be displayed here", 
                        font=("Arial", 14), bg="#f8f9fa")
        label.pack(pady=50)
        
        # Example of how a listbox could be used
        listbox = tk.Listbox(parent, width=80, height=20)
        listbox.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Add some example invoices
        for i in range(1, 11):
            listbox.insert(tk.END, f"Invoice #{i} - Client Name - {datetime.now().strftime('%Y-%m-%d')} - $ {100*i}.00")
    
    def add_item(self):
        desc = self.item_desc.get()
        qty = self.item_qty.get()
        price = self.item_price.get()
        
        if not desc or not qty or not price:
            messagebox.showerror("Error", "Please fill all item fields")
            return
        
        try:
            qty_val = float(qty)
            price_val = float(price)
            total = qty_val * price_val
            
            self.items.append({
                "description": desc,
                "quantity": qty_val,
                "price": price_val,
                "total": total
            })
            
            self.tree.insert("", tk.END, values=(desc, qty, f"${price_val:.2f}", f"${total:.2f}"))
            
            # Clear the form
            self.item_desc.delete(0, tk.END)
            self.item_qty.delete(0, tk.END)
            self.item_price.delete(0, tk.END)
            
            self.calculate_totals()
            
        except ValueError:
            messagebox.showerror("Error", "Quantity and Price must be numbers")
    
    def calculate_totals(self):
        subtotal = sum(item["total"] for item in self.items)
        
        try:
            tax_rate = float(self.tax_percent.get())
        except ValueError:
            tax_rate = 0
            
        try:
            discount_rate = float(self.discount_percent.get())
        except ValueError:
            discount_rate = 0
        
        tax_amount = subtotal * (tax_rate / 100)
        discount_amount = subtotal * (discount_rate / 100)
        total = subtotal + tax_amount - discount_amount
        
        self.subtotal_var.set(f"${subtotal:.2f}")
        self.tax_amount_var.set(f"${tax_amount:.2f}")
        self.discount_amount_var.set(f"${discount_amount:.2f}")
        self.total_var.set(f"${total:.2f}")
    
    def save_invoice(self):
        if not self.items:
            messagebox.showerror("Error", "Please add at least one item to the invoice")
            return
        
        # In a real app, you would save to a database or file
        self.calculate_totals()
        self.invoice_number += 1
        self.invoice_num.delete(0, tk.END)
        self.invoice_num.insert(0, str(self.invoice_number))
        
        self.save_settings()
        messagebox.showinfo("Success", "Invoice saved successfully!")
    
    def preview_invoice(self):
        if not self.items:
            messagebox.showerror("Error", "Please add at least one item to the invoice")
            return
        
        # Create a preview window
        preview = tk.Toplevel(self.root)
        preview.title("Invoice Preview")
        preview.geometry("900x900")
        
        # Create a preview frame
        preview_frame = tk.Frame(preview)
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create a text widget for preview
        text_widget = scrolledtext.ScrolledText(preview_frame, wrap=tk.WORD, font=("Courier New", 12))
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # Generate invoice text
        invoice_text = self.generate_invoice_text()
        text_widget.insert(tk.END, invoice_text)
        text_widget.config(state=tk.DISABLED)  # Make it read-only
        
        # Add buttons frame
        buttons_frame = tk.Frame(preview_frame)
        buttons_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Add download button
        download_btn = tk.Button(buttons_frame, text="Download as Text", 
                                command=lambda: self.download_invoice(invoice_text))
        download_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Add print button
        print_btn = tk.Button(buttons_frame, text="Print", 
                             command=lambda: self.print_invoice(invoice_text))
        print_btn.pack(side=tk.LEFT)
    
    def generate_invoice_text(self):
        # Calculate totals
        subtotal = sum(item["total"] for item in self.items)
        
        try:
            tax_rate = float(self.tax_percent.get())
        except ValueError:
            tax_rate = 0
            
        try:
            discount_rate = float(self.discount_percent.get())
        except ValueError:
            discount_rate = 0
        
        tax_amount = subtotal * (tax_rate / 100)
        discount_amount = subtotal * (discount_rate / 100)
        total = subtotal + tax_amount - discount_amount
        
        # Generate the invoice text
        invoice_text = f"""
{'=' * 60}
{'INVOICE':^60}
{'=' * 60}
{'Invoice #:':<15}{self.invoice_num.get():<20}{'Date:':<10}{self.invoice_date.get()}
{'P.O. #:':<15}{self.po_number.get():<20}{'Due Date:':<10}{self.due_date.get()}
{'-' * 60}

{'FROM:':<10}{self.company_name.get()}
{'':<10}{self.company_address.get()}
{'':<10}{self.company_city.get()}
{'':<10}{self.company_email.get()}
{'':<10}{self.company_phone.get()}

{'TO:':<10}{self.client_name.get()}
{'':<10}{self.client_address.get()}
{'':<10}{self.client_city.get()}
{'':<10}{self.client_email.get()}
{'':<10}{self.client_phone.get()}

{'-' * 60}
{'DESCRIPTION':<40}{'QTY':>6}{'PRICE':>10}{'TOTAL':>10}
{'-' * 60}
"""
        for item in self.items:
            desc = item['description'][:38]  # Limit description length
            invoice_text += f"{desc:<40}{item['quantity']:>6}{item['price']:>10.2f}{item['total']:>10.2f}\n"
        
        invoice_text += f"{'-' * 60}\n"
        invoice_text += f"{'Subtotal:':<50}${subtotal:>9.2f}\n"
        invoice_text += f"{'Tax (' + str(tax_rate) + '%):':<50}${tax_amount:>9.2f}\n"
        invoice_text += f"{'Discount (' + str(discount_rate) + '%):':<50}${discount_amount:>9.2f}\n"
        invoice_text += f"{'TOTAL:':<50}${total:>9.2f}\n"
        invoice_text += f"{'=' * 60}\n"
        invoice_text += f"\nThank you for your business!\n"
        
        return invoice_text
    
    def download_invoice(self, invoice_text):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            with open(file_path, "w") as f:
                f.write(invoice_text)
            messagebox.showinfo("Success", f"Invoice downloaded to {file_path}")
    
    def print_invoice(self, invoice_text):
        # In a real app, this would send to a printer
        # For now, we'll just save to a text file
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            with open(file_path, "w") as f:
                f.write(invoice_text)
            messagebox.showinfo("Success", f"Invoice saved to {file_path}")
    
    def new_invoice(self):
        # Clear all fields
        self.client_name.delete(0, tk.END)
        self.client_address.delete(0, tk.END)
        self.client_city.delete(0, tk.END)
        self.client_email.delete(0, tk.END)
        self.client_phone.delete(0, tk.END)
        self.po_number.delete(0, tk.END)
        
        # Clear items
        self.items = []
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Update invoice number
        self.invoice_number += 1
        self.invoice_num.delete(0, tk.END)
        self.invoice_num.insert(0, str(self.invoice_number))
        
        # Update dates
        self.invoice_date.delete(0, tk.END)
        self.invoice_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        self.due_date.delete(0, tk.END)
        self.due_date.insert(0, (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"))
        
        # Reset totals
        self.subtotal_var.set("$0.00")
        self.tax_amount_var.set("$0.00")
        self.discount_amount_var.set("$0.00")
        self.total_var.set("$0.00")
        self.tax_percent.delete(0, tk.END)
        self.tax_percent.insert(0, "0")
        self.discount_percent.delete(0, tk.END)
        self.discount_percent.insert(0, "0")
        
        self.save_settings()

if __name__ == "__main__":
    root = tk.Tk()
    app = InvoiceApp(root)
    root.mainloop()