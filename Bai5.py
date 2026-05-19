print('=======================================')
print('KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI')
print('=======================================')

continue_program = 'y'

while continue_program == 'y':

    employee_name = ''

    while employee_name == '':
        employee_name = input('Nhập họ tên nhân viên: ')

        if employee_name == '':
            print('Họ tên không được để trống!')

    department_name = ''

    while department_name == '':
        department_name = input('Nhập phòng ban: ')

        if department_name == '':
            print('Phòng ban không được để trống!')

    employee_age = 0

    while employee_age <= 18:
        employee_age = int(input('Nhập tuổi nhân viên ( >18 ): '))

        if employee_age <= 18:
            print('Tuổi không hợp lệ!')

    base_salary = 0

    while base_salary <= 0:
        base_salary = float(input('Nhập lương cơ bản (Ví dụ: 15000000): '))

        if base_salary <= 0:
            print('Lương phải lớn hơn 0!')

    kpi_score = 0

    while kpi_score < 1.0 or kpi_score > 5.0:
        kpi_score = float(input('Nhập điểm KPI (1.0 - 5.0): '))

        if kpi_score < 1.0 or kpi_score > 5.0:
            print('Điểm KPI không hợp lệ!')

    print('\n====================================')
    print('      E-PROFILE CẬP NHẬT')
    print('====================================')

    print(f'Họ tên        : {employee_name}')
    print(f'Phòng ban     : {department_name}')
    print(f'Tuổi          : {employee_age}')
    print(f'Lương cơ bản  : {base_salary}')
    print(f'Điểm KPI      : {kpi_score}')

    print('\n====================================')
    print('          IT SYSTEM LOG')
    print('====================================')

    print(f'employee_name  = {employee_name} | {type(employee_name)}')
    print(f'department_name = {department_name} | {type(department_name)}')
    print(f'employee_age   = {employee_age} | {type(employee_age)}')
    print(f'base_salary    = {base_salary} | {type(base_salary)}')
    print(f'kpi_score      = {kpi_score} | {type(kpi_score)}')
    continue_program = input('\nTiếp tục nhập nhân viên khác? (y/n): ')

print('\nHệ thống HR đã kết thúc.')