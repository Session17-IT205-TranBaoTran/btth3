# I. Tài liệu Phân tích và Thiết kế Giải pháp1. Phân biệt sự khác biệt toán
# học giữa combinations và permutationsitertools.combinations(iterable, r) (Tổ hợp):
# Tạo ra các tập hợp con gồm $r$ phần tử từ danh sách ban đầu mà không quan tâm đến thứ tự xuất hiện 
# của các phần tử.Ví dụ: Tổ hợp của ('A', 'B') và ('B', 'A') được coi là giống nhau và hệ thống chỉ 
# giữ lại một cặp duy nhất đại diện.Lý do bắt buộc dùng cho giải đấu vòng tròn một lượt: Trong thể thức này, 
# mỗi đội chỉ gặp nhau đúng 1 lần duy nhất (Trận đấu giữa T1 vs GEN.G cũng chính là trận GEN.G vs T1). Do đó,
# sử dụng tổ hợp chập 2 sẽ loại bỏ hoàn toàn các cặp đấu đảo ngược, phản ánh chính xác lịch thi đấu thực 
# tế.itertools.permutations(iterable, r) (Chỉnh hợp):Tạo ra các tập hợp con gồm $r$ phần tử mà có quan \
    # tâm đến thứ tự xuất hiện.Ví dụ: Chỉnh hợp sẽ sinh ra cả hai cặp ('A', 'B') và ('B', 'A') độc lập
    # vì vị trí đứng trước/sau tạo nên sự khác biệt (thường ứng dụng cho giải đấu có lượt đi và lượt về).2.
    # Luồng thuật toán sinh mã ID và cơ chế điền số 0 (Padding)Để tự động chuyển đổi số thứ tự (1, 2, 3...) 
    # thành định dạng chuỗi có hai chữ số cố định (01, 02, 03...), 
# chương trình ứng dụng cú pháp định dạng chuỗi nâng cao của F-String trong Python:Pythonf"{index:02d}"
# index: Biến số nguyên chứa số thứ tự trận đấu hiện tại.: : Dấu phân tách bắt đầu phần cấu hình định dạng.0 :
# Ký tự sẽ được lấp đầy vào các khoảng trống còn thiếu (padding character).2 : Độ dài tối thiểu bắt buộc của 
# chuỗi kết quả.d : Xác định kiểu dữ liệu đầu vào là một số nguyên (Decimal).Nếu số thứ tự chỉ có 1 chữ 
# số (ví dụ: 1), Python sẽ tự động chèn thêm một ký tự 0 vào phía trước để đảm bảo chuỗi đạt độ dài 
# là 2, tạo ra kết quả mong muốn là "01".


# code đã triển khai:
import itertools

teams_list = []
match_schedule = []

def register_teams():
    """Nhập danh sách đội tuyển, làm sạch dữ liệu và lọc bỏ các tên trùng lặp."""
    global teams_list
    print("--- NHẬP DANH SÁCH ---")
    user_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    raw_teams = [team.strip().upper() for team in user_input.split(",") if team.strip()]
    
    unique_teams = []
    for team in raw_teams:
        if team not in unique_teams:
            unique_teams.append(team)
            
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def generate_schedule():
    """Tạo lịch thi đấu vòng tròn một lượt sử dụng itertools.combinations."""
    global match_schedule
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
        
    pairs = list(itertools.combinations(teams_list, 2))
    match_schedule = [f"{team1} vs {team2}" for team1, team2 in pairs]
    
    for idx, match in enumerate(match_schedule, 1):
        print(f"{idx}. {match}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

def generate_match_ids():
    """Tách tên đội, xử lý cắt chuỗi padding ký tự và sinh mã trận đấu tự động."""
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
        
    for idx, match in enumerate(match_schedule, 1):
        teams = match.split(" vs ")
        team1 = teams[0]
        team2 = teams[1]
        
        code1 = f"{team1[0:3]:X<3}"
        code2 = f"{team2[0:3]:X<3}"
        
        match_id = f"M{idx:02d}-{code1}-{code2}"
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def main():
    """Luồng điều khiển chính hiển thị menu hệ thống."""
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        print()
        
        if choice == "1":
            register_teams()
        elif choice == "2":
            generate_schedule()
        elif choice == "3":
            generate_match_ids()
        elif choice == "4":
            print("Hệ thống đang đóng. Tạm biệt!")
            break

main()









