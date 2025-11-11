from PyQt5.QtWidgets import (
    QMainWindow, QLineEdit,  QPushButton, QMessageBox, QLabel, QGraphicsOpacityEffect, QDateEdit,
      QComboBox, QTableWidget, QTableWidgetItem, QDateTimeEdit
    )
from PyQt5.QtCore import QDate, pyqtSignal, QObject
from PyQt5 import uic
from database import Database


class Login(QMainWindow):
    def __init__(self):
        super(Login, self).__init__()
        uic.loadUi('login_page.ui', self)

        self.properties()
       
    def properties(self):
        self.background_label = self.findChild(QLabel, 'background')
        self.login_label = self.findChild(QLabel, 'login')
        self.login_button = self.findChild(QPushButton,'login')
        self.back_to_button = self.findChild(QPushButton,'back_to_register')
        self.back_to_start_button = self.findChild(QPushButton, 'to_start')
        self.username = self.findChild(QLineEdit,'username_field')
        self.password = self.findChild(QLineEdit,'password_field')

        self.user = self.username.text()

        self.login_button.clicked.connect(self.login_user)
        self.back_to_start_button.clicked.connect(self.back_to_start)
        self.back_to_button.clicked.connect(self.to_register)

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.3)
        self.background_label.setGraphicsEffect(opacity)

        return self.user
            
    def back_to_start(self):
        self.hide()
        self.new_window = Start()
        self.new_window.show()

    def to_register(self):
        self.hide()
        self.new_window = Register()
        self.new_window.show()

    def login_user(self):
        self.Username = self.username.text()
        self.Password = self.password.text()

        db = Database('expense.db')

        user_id = db.login_user(self.Username, self.Password)
        if user_id:
            #self.expense_window = ExpenseWindow(user_id)
            #self.expense_window.show()
            self.dashboard_window = Dashboard(user_id)
            self.dashboard_window.show()
            self.close()
        else:
            QMessageBox.critical(self, 'Error!', 'Invalid Username or Password')
    
        
class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('register_page.ui', self)

        self.d_base = Database('expense.db')
        self.d_base.create_table()

        self.properties()

    def properties(self):
        self.background_label = self.findChild(QLabel, 'background')
        self.username = self.findChild(QLineEdit,'username_field')
        self.email = self.findChild(QLineEdit,'email_field')
        self.password = self.findChild(QLineEdit,'password_field')
        self.confirm_password = self.findChild(QLineEdit,'confirm_password_field')
        self.back_to_login_button = self.findChild(QPushButton,'back_to_login')
        self.register = self.findChild(QPushButton,'reg')
        self.to_start_button = self.findChild(QPushButton, 'start')

        self.back_to_login_button.clicked.connect(self.to_login)
        self.to_start_button.clicked.connect(self.to_start)
        self.register.clicked.connect(self.register_user)
        

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.3)
        self.background_label.setGraphicsEffect(opacity)

    def to_login(self):
        self.hide()
        self.next_window = Login()
        self.next_window.show()

    def to_start(self):
        self.hide()
        self.new_window = Start()
        self.new_window.show()

    def register_user(self):
        vowels = ['a','e','i','u']
        username = self.username.text() 
        email = self.email.text()
        password = self.password.text()
        confirm_password = self.confirm_password.text()

        db = Database('expense.db')

        try:

            if not username or not email or not password or not confirm_password:
                # self.username.setStyleSheet('''
                #                                 border: 2px solid #b90000;
                #                             ''')
                # self.email.setStyleSheet('''
                #                                 border: 2px solid #b90000;
                #                             ''')
                # self.password.setStyleSheet('''
                #                                 border: 2px solid #b90000;
                #                             ''')
                # self.confirm_password.setStyleSheet('''
                #                                 border: 2px solid #b90000;
                #                             ''')
                QMessageBox.critical(self, 'Error!', 'Please Fill All Fields.')
            
            elif (
                'a' not in username and
                'i' not in username and
                'e' not in username and
                'o' not in username and
                'u' not in username
            ): 
                self.username.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Error!', 'Invalid Username!')
                self.username.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.username.setStyleSheet('''self.username:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')
            elif username.isdigit():
                self.username.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Error!', 'Invalid Username!')
                self.username.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.username.setStyleSheet('''self.username:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')

            elif '@' not in email or not email.endswith('.com'):
                self.email.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Error!', 'Please Enter A Valid Email.')
                self.email.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.email.setStyleSheet('''self.email:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')

            elif Database.check_email(email=email):
                self.email.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Error!', 'User Registered Already!')
                self.email.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.email.setStyleSheet('''self.email:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')



            elif len(password) < 4:
                self.password.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Password Too Short!', 'Please enter atleast 4 Characters.')
                self.password.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.password.setStyleSheet('''self.password:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')

            elif password == confirm_password:
                if db.register_user(username, email, password):
                    QMessageBox.information(self, 'Success!', 'Registration Successful!')
                    self.close()
                    self.new = Login()
                    self.new.show()
            else:
                self.password.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                self.confirm_password.setStyleSheet('''
                                                border: 2px solid #b90000;
                                            ''')
                QMessageBox.critical(self, 'Error!', 'Passwords Do Not Match!')
                self.password.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.username.setStyleSheet('''self.password:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')
                self.confirm_password.setStyleSheet('''
                                                border: border-bottom: 2px solid #7a7a7a;
                                                border-radius: 15px
                                            ''')
                self.username.setStyleSheet('''self.confirm:focus{
                                    border: border-bottom: 2px solid #7a7a7a;
                                    border-radius: 15px
                                }             
                                ''')
        except Exception as e:
            print(f'Error: {e}')

        
    
        
        
class Start(QMainWindow):
    def __init__(self):
        super().__init__()
        
        uic.loadUi('start_page.ui', self)

        self.properties()
        
    def update_expense_table(self):
        expenses = self.d_base.get_expenses(Login().user)   


    def properties(self):
        self.login_button = self.findChild(QPushButton, 'login')
        self.register_button = self.findChild(QPushButton, 'register_button')

        self.register_button.clicked.connect(self.register_page)
        self.login_button.clicked.connect(self.login_page)
    
    def register_page(self):
        self.hide()
        self.next_page = Register()
        self.next_page.show()

    def login_page(self):
        self.hide()
        self.new_page = Login()
        self.new_page.show()


class Dashboard(QMainWindow):
    def __init__(self, user_id):
        super().__init__()
        uic.loadUi('dashboard.ui', self)

        print(f'{Login().user}----')

        self.user_name_label = self.findChild(QLabel, 'username')
        self.user_name_label.setText(Login().user)

        # self.walet_balance_label = self.findChild(QLabel, 'account')

        # self.wallet_balance = 0

        self.user_id = user_id
        self.db = Database('expense.db')
        self.expense_table = self.findChild(QTableWidget, 'expenseTable')
        self.expense_table.setHorizontalHeaderLabels(['Date', 'Amount', 'Category', 'Description'])
        # self.ammount = ammount

        self.total = self.findChild(QLabel,'total')
        self.recent = self.findChild(QLabel,'recentExpense')
        #self.recent.setText(self.expense_table(0))

        #self.user_name_label.setText(self.db.get_username(self.user_id))

        self.update_expense_table()
        #self.update_labels()

        self.properties()

    def update_wallet_balance(self, ammount:float):
        #self.wallet_balance = updated_balance
        try:
            self.wallet_balance += ammount
            self.walet_balance_label.setText(f'{self.wallet_balance:.2f}')
            self.show()
        except Exception as e:
            print(f'an error occured: {e}')

    def properties(self):
        
        
        #self.user_name_label.setText(f'Welcome @User.')
        self.background_label = self.findChild(QLabel, 'background')
        self.fund_button = self.findChild(QPushButton, 'fund')
        self.add_expense_button = self.findChild(QPushButton,'add')
        self.delete_button = self.findChild(QPushButton,'dee')
        self.view_profile_button = self.findChild(QPushButton,'view')
        self.logout_button = self.findChild(QPushButton,'out')
        

        self.logout_button.clicked.connect(self.logout)
        self.add_expense_button.clicked.connect(self.add_expense)
        self.delete_button.clicked.connect(self.delete_expense_page)
        #self.fund_button.clicked.connect(self.to_fund)
        self.view_profile_button.clicked.connect(self.profile)

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.5)
        self.background_label.setGraphicsEffect(opacity)

    def logout(self):
        confirm = QMessageBox.question(self, 'Confirm!', 'Are You Sure You Want To Logout?', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            self.close()
            self.new = Login()
            self.new.show()
        else:
            pass
    def update_expense_table(self):

        amount = []
        expenses = self.db.get_expenses(self.user_id)
        self.expense_table.setRowCount(0)

        for index, expense in enumerate(expenses):
            #print(expense[0])
            self.expense_table.setRowCount(index + 1)
            #self.expense_table.setItem(index, 0, QTableWidgetItem(str(expense['id'])))
            self.expense_table.setItem(index, 0, QTableWidgetItem(expense['date']))
            self.expense_table.setItem(index, 1, QTableWidgetItem(str(expense['amount'])))
            self.expense_table.setItem(index, 2, QTableWidgetItem(expense['category']))
            self.expense_table.setItem(index, 3, QTableWidgetItem(expense['description']))

            # item = self.expense_table.item(0,2)
            # text = item.text()
            # return self.recent.setText(text)
           
            amount.append(int(expense['amount']))
        #print(sum(amount))
        if amount:
            self.recent.setText(str(expense['amount']))
            self.total.setText(str(sum(amount)))
        else:
            self.recent.setText('0.00')
            self.total.setText('0.00')
        
            #print(str(str(expense['amount'][0])))

            #self.recent.setText(expense(1)['amount'])
            #self.recent.setText(str(index, 1, QTableWidgetItem(str(expense['amount']))))

    # def update_labels(self):
    #     recent_expense = Database.recent_expense()
    #     try:
    #         self.recent.setText(recent_expense)
    #     except Exception as e:
    #         print(f'Error: {e}')

    def add_expense(self):
        #self.hide()
        self.expense_window = ExpenseWindow(self.user_id, self)
        self.expense_window.show()

    def profile(self):
        # self.hide()
        self.window = Profile(self.db, self.user_id)
        self.window.show()

    def delete_expense_page(self):
        #self.hide()
        self.delete_window = DeleteWindow(self.user_id,self)
        self.delete_window.show()

class ExpenseWindow(QMainWindow):
    def __init__(self, user_id, dashbord_window):
        super().__init__()
        uic.loadUi('expense_page.ui', self)

        self.user_id = user_id
        self.dashboard_window = dashbord_window

        self.db = Database('expense.db')
        #self.update_expence_table()

        self.properties()

    def properties(self):
        self.home = self.findChild(QPushButton, 'home')
        self.date = self.findChild(QDateTimeEdit, 'date')
        self.category = self.findChild(QComboBox, 'category')
        self.ammount = self.findChild(QLineEdit, 'ammount')
        self.description = self.findChild(QLineEdit, 'description')
        self.add_button = self.findChild(QPushButton, 'add')
        
        self.home.clicked.connect(self.back_home)
        self.add_button.clicked.connect(self.add_expense)
        self.date.setDate(QDate.currentDate())

    def add_expense(self):
        try:
            date = self.date.date().toString('yyyy-MM-dd')
            ammount = float(self.ammount.text())
            category = self.category.currentText()
            description = self.description.text()

            print(f'id: {self.user_id} date: {date}, amount:{ammount} category:{category} description:{description}')

            message = f'You Are About To Spend {ammount} On {category}!'

            #self.db = Database('expenses.db')
            # for row in self.db:
            #     print(row)

            
            confirm = QMessageBox.question(self, 'Confirm!', message, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

            if confirm == QMessageBox.StandardButton.Yes and self.db.add_expense(self.user_id,date, ammount, category, description):
                self.dashboard_window.update_expense_table()
                #QMessageBox.information(self, 'Success!',message)
                self.close()
                
            else:
                QMessageBox.critical(self, 'Failed!', 'Failed To Add Expense!')
            
        except ValueError:
            self.ammount.setStyleSheet('''
                                            border: 2px solid #b90000;
                                        ''')
            QMessageBox.critical(self, 'Error!', 'Invalid Amount!')
            self.ammount.setStyleSheet('''
                                            border: border-bottom: 2px solid #7a7a7a;
                                            border-radius: 15px
                                        ''')
            self.ammount.setStyleSheet('''self.ammount:focus{
                                border: border-bottom: 2px solid #7a7a7a;
                                border-radius: 15px
                            }             
                            ''')
    def back_home(self):
        self.close()
        

class DeleteWindow(QMainWindow):
    def __init__(self, user_id,dashboard_window):
        super(DeleteWindow, self).__init__()
        uic.loadUi('delete_expense_page.ui', self)

        self.delete_button = self.findChild(QPushButton, 'del')
        self.delete_button.clicked.connect(self.delete_expense)
        self.dashboard_window = dashboard_window

        self.user_id = user_id
        self.db = Database('expense.db')
        self.expense_table = self.findChild(QTableWidget, 'table')
        self.expense_table.setHorizontalHeaderLabels(['Id','Date', 'Amount', 'Category', 'Description'])

        self.update_expense_table()
        self.home_button = self.findChild(QPushButton, 'ho')
        self.home_button.clicked.connect(self.home)

        self.properties()

    def properties(self):
        
        # self.expense_button = self.findChild(QPushButton, 'expense')
        self.background = self.findChild(QLabel, 'background')

        
        #self.logout_button.clicked.connect(self.logout)

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.5)
        self.background.setGraphicsEffect(opacity)

    def update_expense_table(self):
            expenses = self.db.get_expenses(self.user_id)
            self.expense_table.setRowCount(0)

            for index, expense in enumerate(expenses):
                self.expense_table.setRowCount(index + 1)
                self.expense_table.setItem(index, 0, QTableWidgetItem(str(expense['id'])))
                self.expense_table.setItem(index, 1, QTableWidgetItem(expense['date']))
                self.expense_table.setItem(index, 2, QTableWidgetItem(str(expense['amount'])))
                self.expense_table.setItem(index, 3, QTableWidgetItem(expense['category']))
                self.expense_table.setItem(index, 4, QTableWidgetItem(expense['description']))

    def delete_expense(self):
        #self.hide()
        selected_row = self.expense_table.currentRow()
        
        if selected_row == -1:
            QMessageBox.warning(self, 'Error!', 'No Expense Has Been Made Yet')
            return
        id = self.expense_table.item(selected_row, 0).text()
        confirm = QMessageBox.question(self, 'Delete Expense From History?', ' You Cant\'t restore after Deleting!', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if confirm == QMessageBox.StandardButton.Yes and self.db.delete_expense(id):
            #self.expense_table.removeRow(selected_row)
            QMessageBox.information(self, 'Success!', 'Expense Deleted Successfully!')
        self.dashboard_window.update_expense_table()
        self.close()
        # self.expense_window = Dashboard(self.user_id)
        # self.expense_window.show() 
        # 
    def home(self):
        self.close()
        # self.new_win = Dashboard(self.user_id)   
        # self.new_win.show()

    # def logout(self):
    #     self.hide()
    #     self.new = Login()   
    #     self.new.show()


    def properties(self):
        self.ok_button = self.findChild(QPushButton,'ok')
        self.background = self.findChild(QLabel, 'background')
        
        self.button1 = self.findChild(QPushButton, 'one')
        self.button2 = self.findChild(QPushButton, 'two')
        self.button3 = self.findChild(QPushButton, 'three')
        self.button4 = self.findChild(QPushButton, 'four')
        self.button5 = self.findChild(QPushButton, 'five')
        self.button6 = self.findChild(QPushButton, 'six')
        self.button7 = self.findChild(QPushButton, 'seven')
        self.button8 = self.findChild(QPushButton, 'eight')
        self.button9 = self.findChild(QPushButton, 'nine')
        self.button0 = self.findChild(QPushButton, 'zero')
        self.backspace_button = self.findChild(QPushButton, 'backspace')
        self.clear_button = self.findChild(QPushButton, 'clear')

        # self.button1.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button1.text()))
        # self.button2.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button2.text()))
        # self.button3.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button3.text()))
        # self.button4.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button4.text()))
        # self.button5.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button5.text()))
        # self.button6.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button6.text()))
        # self.button7.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button7.text()))
        # self.button8.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button8.text()))
        # self.button9.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button9.text()))
        # self.button0.clicked.connect(lambda:self.ammount_field.setText(self.ammount_field.text() + self.button0.text()))
        # self.clear_button.clicked.connect(lambda:self.ammount_field.setText(''))
        # self.backspace_button.clicked.connect(
        #     lambda:self.ammount_field.setText(self.ammount_field.text()[:-1] if self.ammount_field.text() else '')
        #     )
        # self.ok_button.clicked.connect(self.add_funds)

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.3)
        self.background.setGraphicsEffect(opacity)

    def add_funds(self):
        # self.wallet_balance += ammount
        # self.funding_done_signal.emit(self.wallet_balance)
        #update_balance = self.wallet_balance + ammount_added
        ammount = float(self.ammount_field.text())
        # self.wallet_balance += ammount
        self.funding_done_signal.emit(ammount)
        #self.close()

class Profile(QMainWindow):
    def __init__(self, app, user_id):
        super(Profile, self).__init__()

        self.username_label = self.findChild(QLabel, 'username')
        self.email_label = self.findChild(QLabel, 'email')
        self.password_label = self.findChild(QLabel, 'password')

        self.app = app 
        self.user_id = user_id

        #self.display_user()
        uic.loadUi('profile_page.ui', self )

        self.properties()

    def display_profile(self):
        username, email, password = self.app.get_userProfile(self.user_id)
        asterisks = '*' * len(password)
        self.username_label.setText(username)
        self.email_label.setText(email)
        self.password_label.setText(asterisks)



    def properties(self):
        self.dasboard_button = self.findChild(QPushButton, 'dash')
        self.logout_button = self.findChild(QPushButton, 'log_b')
        self.background = self.findChild(QLabel, 'background')

        #self.logout_button.clicked.connect(self.logout)
        self.dasboard_button.clicked.connect(self.dashboard)

        opacity = QGraphicsOpacityEffect()
        opacity.setOpacity(0.3)
        self.background.setGraphicsEffect(opacity)

    def logout(self):
        Dashboard(self).close()
        self.close()
        self.next_window = Login()
        self.next_window.show()

    def dashboard(self):
        self.close()

    # def show_funding_window(self):
        

    # def add_funds(self,ammount):
    #     self.funding_window.add_funds(ammount)