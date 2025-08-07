using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.Net.Http;
using Newtonsoft.Json;

namespace DoorLock
{
    public partial class Register : Form
    {
        private int borderSize = 2;
        private Size formSize;
        public Register()
        {
            InitializeComponent();
            this.Padding = new Padding(borderSize);

            cborank.Items.Add("--Select Rank--");
            cborank.Items.Add("Police General");
            cborank.Items.Add("Corporal");
            cborank.Items.Add("Master sergeant");
            cborank.Items.Add("Brigadier general");
            cborank.Items.Add("Police captain");
            cborank.Items.Add("Sergeant");
            cborank.Items.Add("Colonel");
            cborank.Items.Add("Inspector to police lieutenant");
            cborank.Items.Add("Lieutenant");
            cborank.Items.Add("General");
            cborank.Items.Add("Constable");
            cborank.Items.Add("Private first class");
            cborank.Items.Add("Superintendent");

            cborank.DropDownStyle = ComboBoxStyle.DropDownList;
            cborank.SelectedIndex = 0;

            cbocountry.Items.Add("Afghanistan");
            cbocountry.Items.Add("Albania");
            cbocountry.Items.Add("Algeria");
            cbocountry.Items.Add("Andorra");
            cbocountry.Items.Add("Angola");
            cbocountry.Items.Add("Antigua and Barbuda");
            cbocountry.Items.Add("Argentina");
            cbocountry.Items.Add("Armenia");
            cbocountry.Items.Add("Australia");
            cbocountry.Items.Add("Austria");
            cbocountry.Items.Add("Azerbaijan");
            cbocountry.Items.Add("Bahamas");
            cbocountry.Items.Add("Bahrain");
            cbocountry.Items.Add("Bangladesh");
            cbocountry.Items.Add("Barbados");
            cbocountry.Items.Add("Belarus");
            cbocountry.Items.Add("Belgium");
            cbocountry.Items.Add("Belize");
            cbocountry.Items.Add("Benin");
            cbocountry.Items.Add("Bhutan");
            cbocountry.Items.Add("Bolivia");
            cbocountry.Items.Add("Bosnia and Herzegovina");
            cbocountry.Items.Add("Botswana");
            cbocountry.Items.Add("Brazil");
            cbocountry.Items.Add("Brunei");
            cbocountry.Items.Add("Bulgaria");
            cbocountry.Items.Add("Burkina Faso");
            cbocountry.Items.Add("Burundi");
            cbocountry.Items.Add("Cabo Verde");
            cbocountry.Items.Add("Cambodia");
            cbocountry.Items.Add("Cameroon");
            cbocountry.Items.Add("Canada");
            cbocountry.Items.Add("Central African Republic");
            cbocountry.Items.Add("Chad");
            cbocountry.Items.Add("Chile");
            cbocountry.Items.Add("China");
            cbocountry.Items.Add("Colombia");
            cbocountry.Items.Add("Comoros");
            cbocountry.Items.Add("Congo, Democratic Republic of the");
            cbocountry.Items.Add("Congo, Republic of the");
            cbocountry.Items.Add("Costa Rica");
            cbocountry.Items.Add("Cote d'Ivoire");
            cbocountry.Items.Add("Croatia");
            cbocountry.Items.Add("Cuba");
            cbocountry.Items.Add("Cyprus");
            cbocountry.Items.Add("Czech Republic (Czechia)");
            cbocountry.Items.Add("Denmark");
            cbocountry.Items.Add("Djibouti");
            cbocountry.Items.Add("Dominica");
            cbocountry.Items.Add("Dominican Republic");
            cbocountry.Items.Add("East Timor (Timor-Leste)");
            cbocountry.Items.Add("Ecuador");
            cbocountry.Items.Add("Egypt");
            cbocountry.Items.Add("El Salvador");
            cbocountry.Items.Add("Equatorial Guinea");
            cbocountry.Items.Add("Eritrea");
            cbocountry.Items.Add("Estonia");
            cbocountry.Items.Add("Eswatini");
            cbocountry.Items.Add("Ethiopia");
            cbocountry.Items.Add("Fiji");
            cbocountry.Items.Add("Finland");
            cbocountry.Items.Add("France");
            cbocountry.Items.Add("Gabon");
            cbocountry.Items.Add("Gambia");
            cbocountry.Items.Add("Georgia");
            cbocountry.Items.Add("Germany");
            cbocountry.Items.Add("Ghana");
            cbocountry.Items.Add("Greece");
            cbocountry.Items.Add("Grenada");
            cbocountry.Items.Add("Guatemala");
            cbocountry.Items.Add("Guinea");
            cbocountry.Items.Add("Guinea-Bissau");
            cbocountry.Items.Add("Guyana");
            cbocountry.Items.Add("Haiti");
            cbocountry.Items.Add("Honduras");
            cbocountry.Items.Add("Hungary");
            cbocountry.Items.Add("Iceland");
            cbocountry.Items.Add("India");
            cbocountry.Items.Add("Indonesia");
            cbocountry.Items.Add("Iran");
            cbocountry.Items.Add("Iraq");
            cbocountry.Items.Add("Ireland");
            cbocountry.Items.Add("Israel");
            cbocountry.Items.Add("Italy");
            cbocountry.Items.Add("Jamaica");
            cbocountry.Items.Add("Japan");
            cbocountry.Items.Add("Jordan");
            cbocountry.Items.Add("Kazakhstan");
            cbocountry.Items.Add("Kenya");
            cbocountry.Items.Add("Kiribati");
            cbocountry.Items.Add("Korea, North");
            cbocountry.Items.Add("Korea, South");
            cbocountry.Items.Add("Kosovo");
            cbocountry.Items.Add("Kuwait");
            cbocountry.Items.Add("Kyrgyzstan");
            cbocountry.Items.Add("Laos");
            cbocountry.Items.Add("Latvia");
            cbocountry.Items.Add("Lebanon");
            cbocountry.Items.Add("Lesotho");
            cbocountry.Items.Add("Liberia");
            cbocountry.Items.Add("Libya");
            cbocountry.Items.Add("Liechtenstein");
            cbocountry.Items.Add("Lithuania");
            cbocountry.Items.Add("Luxembourg");
            cbocountry.Items.Add("Madagascar");
            cbocountry.Items.Add("Malawi");
            cbocountry.Items.Add("Malaysia");
            cbocountry.Items.Add("Maldives");
            cbocountry.Items.Add("Mali");
            cbocountry.Items.Add("Malta");
            cbocountry.Items.Add("Marshall Islands");
            cbocountry.Items.Add("Mauritania");
            cbocountry.Items.Add("Mauritius");
            cbocountry.Items.Add("Mexico");
            cbocountry.Items.Add("Micronesia");
            cbocountry.Items.Add("Moldova");
            cbocountry.Items.Add("Monaco");
            cbocountry.Items.Add("Mongolia");
            cbocountry.Items.Add("Montenegro");
            cbocountry.Items.Add("Morocco");
            cbocountry.Items.Add("Mozambique");
            cbocountry.Items.Add("Myanmar (Burma)");
            cbocountry.Items.Add("Namibia");
            cbocountry.Items.Add("Nauru");
            cbocountry.Items.Add("Nepal");
            cbocountry.Items.Add("Netherlands");
            cbocountry.Items.Add("New Zealand");
            cbocountry.Items.Add("Nicaragua");
            cbocountry.Items.Add("Niger");
            cbocountry.Items.Add("Nigeria");
            cbocountry.Items.Add("North Macedonia");
            cbocountry.Items.Add("Norway");
            cbocountry.Items.Add("Oman");
            cbocountry.Items.Add("Pakistan");
            cbocountry.Items.Add("Palau");
            cbocountry.Items.Add("Palestine");
            cbocountry.Items.Add("Panama");
            cbocountry.Items.Add("Papua New Guinea");
            cbocountry.Items.Add("Paraguay");
            cbocountry.Items.Add("Peru");
            cbocountry.Items.Add("Philippines");
            cbocountry.Items.Add("Poland");
            cbocountry.Items.Add("Portugal");
            cbocountry.Items.Add("Qatar");
            cbocountry.Items.Add("Romania");
            cbocountry.Items.Add("Russia");
            cbocountry.Items.Add("Rwanda");
            cbocountry.Items.Add("Saint Kitts and Nevis");
            cbocountry.Items.Add("Saint Lucia");
            cbocountry.Items.Add("Saint Vincent and the Grenadines");
            cbocountry.Items.Add("Samoa");
            cbocountry.Items.Add("San Marino");
            cbocountry.Items.Add("Sao Tome and Principe");
            cbocountry.Items.Add("Saudi Arabia");
            cbocountry.Items.Add("Senegal");
            cbocountry.Items.Add("Serbia");
            cbocountry.Items.Add("Seychelles");
            cbocountry.Items.Add("Sierra Leone");
            cbocountry.Items.Add("Singapore");
            cbocountry.Items.Add("Slovakia");
            cbocountry.Items.Add("Slovenia");
            cbocountry.Items.Add("Solomon Islands");
            cbocountry.Items.Add("Somalia");
            cbocountry.Items.Add("South Africa");
            cbocountry.Items.Add("South Sudan");
            cbocountry.Items.Add("Spain");
            cbocountry.Items.Add("Sri Lanka");
            cbocountry.Items.Add("Sudan");
            cbocountry.Items.Add("Suriname");
            cbocountry.Items.Add("Sweden");
            cbocountry.Items.Add("Switzerland");
            cbocountry.Items.Add("Syria");
            cbocountry.Items.Add("Taiwan");
            cbocountry.Items.Add("Tajikistan");
            cbocountry.Items.Add("Tanzania");
            cbocountry.Items.Add("Thailand");
            cbocountry.Items.Add("Togo");
            cbocountry.Items.Add("Tonga");
            cbocountry.Items.Add("Trinidad and Tobago");
            cbocountry.Items.Add("Tunisia");
            cbocountry.Items.Add("Turkey");
            cbocountry.Items.Add("Turkmenistan");
            cbocountry.Items.Add("Tuvalu");
            cbocountry.Items.Add("Uganda");
            cbocountry.Items.Add("Ukraine");
            cbocountry.Items.Add("United Arab Emirates");
            cbocountry.Items.Add("United Kingdom");
            cbocountry.Items.Add("United States");
            cbocountry.Items.Add("Uruguay");
            cbocountry.Items.Add("Uzbekistan");
            cbocountry.Items.Add("Vanuatu");
            cbocountry.Items.Add("Vatican City");
            cbocountry.Items.Add("Venezuela");
            cbocountry.Items.Add("Vietnam");
            cbocountry.Items.Add("Yemen");
            cbocountry.Items.Add("Zambia");
            cbocountry.Items.Add("Zimbabwe");

            cbocountry.DropDownStyle = ComboBoxStyle.DropDownList;
            cbocountry.SelectedIndex = 0;

            cbogender.Items.Add("--Select Gender--");
            cbogender.Items.Add("Male");
            cbogender.Items.Add("Female");

            cbogender.DropDownStyle = ComboBoxStyle.DropDownList;
            cbogender.SelectedIndex = 0;
        }

        private void Register_Load(object sender, EventArgs e)
        {
            this.Text = string.Empty;
            this.ShowIcon = false;
            formSize = this.ClientSize;
        }

        private void btnMinimize_Click(object sender, EventArgs e)
        {
            this.WindowState = FormWindowState.Minimized;
        }

        private void btnMaximize_Click(object sender, EventArgs e)
        {
            if (this.WindowState == FormWindowState.Normal)
                this.WindowState = FormWindowState.Maximized;
            else
                this.WindowState = FormWindowState.Normal;
        }

        private void btnClose_Click(object sender, EventArgs e)
        {
            Application.Exit();
        }

        private void Register_Resize(object sender, EventArgs e)
        {
            AdjustForm();
        }

        private void AdjustForm()
        {
            switch (this.WindowState)
            {
                case FormWindowState.Maximized:
                    this.Padding = new Padding(8, 8, 8, 0);
                    break;
                case FormWindowState.Normal:
                    if (this.Padding.Top != borderSize)
                        this.Padding = new Padding(borderSize);
                    break;
            }
        }

        private void btnBack_Click(object sender, EventArgs e)
        {
            this.Close();
            LandingPage Back = new LandingPage();
            Back.Show();
        }

        private async void btnRegister_Click(object sender, EventArgs e)
        {
            string fname = txtfname.Text;
            string mname = txtmname.Text;
            string lname = txtlname.Text;
            string user = txtuser.Text;
            string pass = txtpass.Text;
            string repass = txtrepass.Text;
            string email = txtemail.Text;
            string phone = txtphone.Text;
            string rank = cborank.SelectedItem?.ToString();
            string country = cbocountry.SelectedItem?.ToString();
            string gender = cbogender.SelectedItem?.ToString();
            string nationality = txtnationality.Text;
            string region = txtregion.Text;
            string postal = txtpostal.Text;
            string street = txtstreet.Text;
            string brgy = txtbrgy.Text;
            string house = txthouse.Text;

            if (string.IsNullOrWhiteSpace(fname) || string.IsNullOrWhiteSpace(lname) || string.IsNullOrWhiteSpace(user) ||
                string.IsNullOrWhiteSpace(pass) || string.IsNullOrWhiteSpace(repass) || string.IsNullOrWhiteSpace(email) ||
                string.IsNullOrWhiteSpace(phone) || string.IsNullOrWhiteSpace(nationality) || string.IsNullOrWhiteSpace(region) ||
                string.IsNullOrWhiteSpace(postal) || string.IsNullOrWhiteSpace(street) || string.IsNullOrWhiteSpace(brgy) ||
                string.IsNullOrWhiteSpace(house))
            {
                MessageBox.Show("Please fill in all fields.", "Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }

            if (pass != repass)
            {
                MessageBox.Show("Password and Confirm Password do not match.", "Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }
            else
            {
                HttpClient client = new HttpClient();
                client.BaseAddress = new Uri("http://192.168.43.221:8000");

                try
                {
                    // Prepare your data to be sent in the request body
                    var postData = new PostData
                    {
                        first_name = fname,
                        middle_name = mname,
                        last_name = lname,
                        rank = rank,
                        userName = user,
                        password = pass,
                        re_password = repass,
                        email = email,
                        phone = phone,
                        country = country,
                        nationality = nationality,
                        gender = gender,
                        region = region,
                        postal = postal,
                        street = street,
                        barangay = brgy,
                        house = house
                    };

                    // Serialize the data to JSON
                    string jsonData = JsonConvert.SerializeObject(postData);

                    // Create the HTTP content with JSON data
                    HttpContent content = new StringContent(jsonData, System.Text.Encoding.UTF8, "application/json");

                    // Send the POST request
                    HttpResponseMessage response = await client.PostAsync("/officer_registration", content);

                    if (response.IsSuccessStatusCode)
                    {
                        // Read the response content as JSON
                        string jsonResponse = await response.Content.ReadAsStringAsync();

                        // Deserialize the JSON response
                        PostData responseData = JsonConvert.DeserializeObject<PostData>(jsonResponse);

                        // Display the response data
                        MessageBox.Show($"Response received:\n" +
                            $"First Name: {responseData.first_name}\n" +
                            $"Middle Name: {responseData.middle_name}\n" +
                            $"Last Name: {responseData.last_name}\n" +
                            $"Rank: {responseData.rank}\n" +
                            $"Username: {responseData.userName}\n" +
                            $"Password: {responseData.password}\n" +
                            $"Re-Enter Password: {responseData.re_password}\n" +
                            $"Email: {responseData.email}\n" +
                            $"Phone: {responseData.phone}\n" +
                            $"Country: {responseData.country}\n" +
                            $"Nationality: {responseData.nationality}\n" +
                            $"Gender: {responseData.gender}\n" +
                            $"Region: {responseData.region}\n" +
                            $"Postal: {responseData.postal}\n" +
                            $"Street: {responseData.street}\n" +
                            $"Barangay: {responseData.barangay}\n" +
                            $"House: {responseData.house}\n");
                        MessageBox.Show($"Registration successful!", "Success", MessageBoxButtons.OK, MessageBoxIcon.Information);
                    }
                    else
                    {
                        MessageBox.Show("Failed to send POST request. Status code: " + response.StatusCode);
                    }
                }
                catch (Exception ex)
                {
                    MessageBox.Show("An error occurred: " + ex.Message);
                    MessageBox.Show($"Ayaw Gumana", "Warning", MessageBoxButtons.OK, MessageBoxIcon.Information);
                }
                finally
                {
                    client.Dispose();
                }
            }



            ClearTextBoxes();
        }
        private void ClearTextBoxes()
        {
            txtfname.Clear();
            txtmname.Clear();
            txtlname.Clear();
            txtuser.Clear();
            txtpass.Clear();
            txtrepass.Clear();
            txtemail.Clear();
            txtphone.Clear();
            txtnationality.Clear();
            txtregion.Clear();
            txtpostal.Clear();
            txtstreet.Clear();
            txtbrgy.Clear();
            txthouse.Clear();
            cborank.SelectedIndex = -1;
            cbocountry.SelectedIndex = -1;
            cbogender.SelectedIndex = -1;
        }

        private void btnUpload_Click(object sender, EventArgs e)
        {
            String imageLocation = "";
            try
            {
                OpenFileDialog dialog = new OpenFileDialog();
                dialog.Filter = "jpg files(*.jpg)|*.jpg| PNG files(*.png)|*.png| All Files(*.*)|*.*";
                if (dialog.ShowDialog() == System.Windows.Forms.DialogResult.OK)
                {
                    imageLocation = dialog.FileName;
                    userimg.ImageLocation = imageLocation;
                }
            }
            catch (Exception)
            {
                MessageBox.Show("An error occured", "Error", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
        }
    }
}
