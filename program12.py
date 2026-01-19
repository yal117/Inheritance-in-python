class BranchOne:
    a = "Branch One has"
    def branch_stock(self, item):
        return item.lower() in ["rose", "jasmine", "strawberry"]

class BranchTwo:
    a = "Branch Two has"
    def branch_stock(self, item):
        return item.lower() in ["lily", "sunflower"]

class BranchThree:
    a = "Branch Three has"
    def branch_stock(self, item):
        return item.lower() in ["rose", "lotus"]

class BranchFour:
    a = "Branch Four has"
    def branch_stock(self, item):
        return item.lower() in ["hibiscus", "jasmine"]

class Office(BranchOne, BranchTwo, BranchThree, BranchFour):

    def check_stock(self, item):
        found = False
        for branch in [BranchOne, BranchTwo, BranchThree, BranchFour]:
            if branch.branch_stock(self, item):
                print(branch.a, item)
                found = True
        if not found:
            raise ValueError("Stock name doesn't exist")
office = Office()

stock_name = input("Enter the Plant name: ")

if stock_name.isalpha():
    try:
        office.check_stock(stock_name)
    except ValueError as e:
        print(e)
else:
    print("Please enter a valid plant name")
