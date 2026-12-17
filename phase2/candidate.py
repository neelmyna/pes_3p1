class Candidate:
    def __init__(self, name = '', qualification = '', year_of_passout = 0, technology = ''):
        self.name = name
        self.qualification = qualification
        self.year_of_passout = year_of_passout
        self.technology = technology

    def __str__(self):
        return f'Name: {self.name}, Qualification: {self.qualification}, YearOfPass: {self.year_of_passout}, Technology: {self.technology}'
        
        # print(self.name, self.qualification, self.year_of_passout, self.technology)
        