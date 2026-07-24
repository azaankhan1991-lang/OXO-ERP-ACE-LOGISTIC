# OXO ERP Installation & Setup Guide

## Complete Step-by-Step Instructions to Run OXO ERP on Your PC

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Pre-Installation Checklist](#pre-installation-checklist)
3. [Step 1: Install Tally Software](#step-1-install-tally-software)
4. [Step 2: Extract OXO ERP Files](#step-2-extract-oxo-erp-files)
5. [Step 3: Configure TDL Files](#step-3-configure-tdl-files)
6. [Step 4: Create Company Database](#step-4-create-company-database)
7. [Step 5: Import Master Data](#step-5-import-master-data)
8. [Step 6: Configure Users & Roles](#step-6-configure-users--roles)
9. [Step 7: Start OXO ERP](#step-7-start-oxo-erp)
10. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Hardware Requirements

| Component | Minimum | Recommended |
|-----------|---------|------------|
| **Processor** | Intel i5 / AMD Ryzen 5 | Intel i7 / AMD Ryzen 7 |
| **RAM** | 8 GB | 16 GB or more |
| **Hard Disk** | 100 GB free space | 200 GB or more |
| **Monitor** | 1366 x 768 pixels | 1920 x 1080 pixels (Full HD) |
| **Internet** | 5 Mbps | 10 Mbps or more |

### Software Requirements

| Software | Version | Notes |
|----------|---------|-------|
| **Operating System** | Windows 10 Pro / Windows Server 2016+ | 64-bit mandatory |
| **TallyPrime** | Release 5.x or higher | Download from tally.com |
| **Tally ERP 9** | Release 6.x or higher | Alternative to TallyPrime |
| **.NET Framework** | 4.7.2 or higher | Installed with TallyPrime |
| **SQL Server** | 2016 SP2+ (Optional) | For advanced reporting |
| **Python** | 3.8+ (Optional) | For data migration scripts |

### Network Requirements

- **Minimum Bandwidth**: 10 Mbps
- **Firewall**: Allow ports 9000-9100 (Tally ports)
- **Ports to Open**: 
  - 9000 (TallyPrime server)
  - 9001 (Multi-user communication)
  - 3306 (MySQL - if using external DB)
  - 1433 (SQL Server - if using external DB)

---

## Pre-Installation Checklist

Before you start, verify you have:

- [ ] Windows 10 Pro or Windows Server 2016+ (64-bit)
- [ ] Administrator access to your PC
- [ ] At least 100 GB free disk space
- [ ] 8 GB RAM minimum (16 GB recommended)
- [ ] Internet connection
- [ ] TallyPrime Release 5.x or Tally ERP 9 Release 6.x installer
- [ ] OXO ERP files downloaded/extracted
- [ ] .NET Framework 4.7.2+ installed
- [ ] User credentials for all 22 roles ready
- [ ] Company details (Logo, Stamp, Signature files ready)

---

## Step 1: Install Tally Software

### Method A: Install TallyPrime Release 5.x (Recommended)

#### 1.1 Download TallyPrime

```
1. Visit: https://www.tally.com/downloads/tallyprime
2. Click "Download TallyPrime Release 5"
3. Select your region and download the installer
4. File size: ~500 MB
5. Downloaded file: TallyPrime_Release5_x64.exe
```

#### 1.2 Run the Installer

```
1. Right-click TallyPrime_Release5_x64.exe
2. Select "Run as Administrator"
3. Click "Next" to accept license terms
4. Choose installation folder:
   - Default: C:\Program Files\Tally Solutions\TallyPrime
   - OR: C:\Tally\TallyPrime (for OXO setup)
5. Click "Install"
6. Wait for installation to complete (5-10 minutes)
7. Restart your PC when prompted
```

#### 1.3 Verify Installation

```
1. Open Start Menu
2. Search for "TallyPrime"
3. Click "TallyPrime" to launch
4. You should see Tally Gateway screen
5. Click "Close" for now
```

### Method B: Install Tally ERP 9 Release 6.x

#### 1.4 Download Tally ERP 9

```
1. Visit: https://www.tally.com/downloads/tally-erp9
2. Click "Download Tally ERP 9 Release 6"
3. Download the installer
4. File size: ~400 MB
5. Downloaded file: TallyERP9_Release6_x64.exe
```

#### 1.5 Run Tally ERP 9 Installer

```
Follow same steps as TallyPrime (1.2 and 1.3)
Installation folder: C:\Program Files\Tally Solutions\Tally ERP 9
```

---

## Step 2: Extract OXO ERP Files

### 2.1 Download OXO ERP Package

```
1. Visit: https://github.com/azaankhan1991-lang/OXO-ERP-ACE-LOGISTIC
2. Click "Code" → "Download ZIP"
3. Save to: C:\Tally\OXO-ERP\
4. File size: ~50 MB
```

### 2.2 Extract Files

```
1. Right-click OXO-ERP-ACE-LOGISTIC.zip
2. Select "Extract All"
3. Destination: C:\Tally\OXO-ERP\
4. Click "Extract"
5. Wait for extraction to complete
```

### 2.3 Verify Folder Structure

After extraction, you should have:

```
C:\Tally\OXO-ERP\
├── README.md
├── INSTALLATION.md
├── USER_GUIDE.md
├── TECHNICAL_DOCUMENTATION.md
├── TDL/
│   ├── 01-CORE-GATEWAY.tdl
│   ├── 02-COMPANY-PROFILE.tdl
│   ├── 03-THEME-SYSTEM.tdl
│   ├── 04-USER-ROLES-SECURITY.tdl
│   ├── 05-DASHBOARD-EXECUTIVE.tdl
│   ├── ... (all 18 TDL files)
│   └── README.md
├── CONFIG/
│   ├── users.config
│   ├── roles.config
│   ├── themes.config
│   └── departments.config
├── SCRIPTS/
│   ├── setup-initial.py
│   ├── migration-legacy-data.py
│   └── backup-automation.py
└── DOCUMENTATION/
    ├── QUICK-START.md
    ├── TDL-DEVELOPMENT.md
    └── TROUBLESHOOTING.md
```

---

## Step 3: Configure TDL Files

### 3.1 Locate TDL Configuration Folder

```
TallyPrime: C:\Program Files\Tally Solutions\TallyPrime\TDL
OR
Tally ERP 9: C:\Program Files\Tally Solutions\Tally ERP 9\TDL
```

### 3.2 Copy OXO ERP TDL Files

```
1. Open File Explorer
2. Navigate to: C:\Tally\OXO-ERP\TDL\
3. Select ALL .tdl files (01-CORE-GATEWAY.tdl through 18-SECURITY.tdl)
4. Right-click → Copy
5. Navigate to TallyPrime/Tally ERP 9 TDL folder (from Step 3.1)
6. Right-click → Paste
7. Overwrite existing files if prompted
```

### 3.3 Verify TDL Files Copied

```
TallyPrime TDL folder should now contain:
✓ 01-CORE-GATEWAY.tdl
✓ 02-COMPANY-PROFILE.tdl
✓ 03-THEME-SYSTEM.tdl
✓ 04-USER-ROLES-SECURITY.tdl
✓ 05-DASHBOARD-EXECUTIVE.tdl
✓ 06-DASHBOARD-FINANCE.tdl
... and all other TDL files
```

### 3.4 Restart TallyPrime/Tally ERP 9

```
1. Close TallyPrime completely
2. Wait 5 seconds
3. Open Start Menu
4. Launch TallyPrime again
5. The TDL files will be automatically loaded
```

---

## Step 4: Create Company Database

### 4.1 Launch TallyPrime

```
1. Double-click TallyPrime icon on desktop
2. OR: Click Start → Search "TallyPrime" → Open
3. Tally Gateway window appears
```

### 4.2 Create New Company

```
1. At Tally Gateway, click "Create Company"
2. Enter Company Details:
   - Company Name: ACE LOGISTIC
   - Mailing Name: ACE LOGISTIC
   - Address: [Your office address]
   - City: [City name]
   - Pin Code: [PIN code]
   - Phone: [Phone number]
   - Email: admin@acelogistic.com
   - Website: www.acelogistic.com
3. Statutory Details:
   - Financial Year: April 2026 - March 2027
   - Books Beginning: 01-Apr-2026
   - Country: [Select your country]
   - GST Registration: [Your GST number]
4. Currency: 
   - Select INR (Indian Rupees) or your currency
5. Accounts Info:
   - Credit/Debit Notes: Enabled
   - Multi-Currency: As needed
   - Voucher Types: Select all
6. Click "Create"
```

### 4.3 Save Company Data

```
1. After company creation, click "Accept"
2. Company will be saved in:
   Default: C:\Program Files\Tally Solutions\TallyPrime\Data\
   OR: C:\Tally\TallyPrime\Data\
3. Company data file: ACE_LOGISTIC.xml or similar
```

---

## Step 5: Import Master Data

### 5.1 Prepare Master Data Files

```
From C:\Tally\OXO-ERP\CONFIG\ folder, you need:
- users.config (User list with roles)
- roles.config (23 role definitions)
- departments.config (7 department mappings)
- document-numbering.config (Auto-numbering setup)
```

### 5.2 Import Users

```
1. Open TallyPrime → Company (ACE LOGISTIC)
2. Go to: Gateway → Setup → User Management
3. Click "New" or "Import Users"
4. Load file: users.config
5. Review user list
6. Click "Import" to create all users
```

### 5.3 Import Departments

```
1. Go to: Gateway → Setup → Departments
2. Click "Import"
3. Load file: departments.config
4. Select all 7 departments:
   - HR Department
   - Accounts Department
   - IT Department
   - Procurement Department
   - Sales Department
   - Warehouse Department
   - Logistics & Transport Department
5. Click "Import"
```

### 5.4 Configure Ledgers & Masters

```
1. Go to: Gateway → Setup → Masters
2. Create Ledger Groups:
   - Assets, Liabilities, Capital, Revenue, Expenses
3. Create Ledgers for:
   - Bank Accounts
   - Cash In Hand
   - Debtors/Creditors
4. Create Stock Groups:
   - Raw Materials, Finished Goods, Services
5. Create Items:
   - Products for your business
```

---

## Step 6: Configure Users & Roles

### 6.1 Create User Accounts

```
Go to: Gateway → Setup → Users

Create these users with their roles:

EXECUTIVE USERS:
1. Username: CEO | Password: CEO@123 | Role: CEO
2. Username: REGIONAL_MGR | Password: RM@123 | Role: Regional Manager
3. Username: COUNTRY_MGR | Password: CM@123 | Role: Country Manager
4. Username: BRANCH_MGR | Password: BM@123 | Role: Company Branch Manager

HR DEPARTMENT:
5. Username: HR_MANAGER | Password: HRM@123 | Role: HR Manager
6. Username: HR_EMP01 | Password: HRE01@123 | Role: HR Executive
7. Username: HR_EMP02 | Password: HRE02@123 | Role: HR Executive
8. Username: HR_EMP03 | Password: HRE03@123 | Role: HR Executive
9. Username: HR_EMP04 | Password: HRE04@123 | Role: HR Executive

ACCOUNTS DEPARTMENT:
10. Username: ACC_MANAGER | Password: ACCM@123 | Role: Accounts Manager
11. Username: ACC_EMP01 | Password: ACC01@123 | Role: Accounts Executive
12. Username: ACC_EMP02 | Password: ACC02@123 | Role: Accounts Executive
13. Username: ACC_EMP03 | Password: ACC03@123 | Role: Accounts Executive
14. Username: ACC_EMP04 | Password: ACC04@123 | Role: Accounts Executive

IT DEPARTMENT:
15. Username: IT_MANAGER | Password: ITM@123 | Role: IT Manager
16. Username: IT_EMP01 | Password: IT01@123 | Role: IT Executive
17. Username: IT_EMP02 | Password: IT02@123 | Role: IT Executive
18. Username: IT_EMP03 | Password: IT03@123 | Role: IT Executive
19. Username: IT_EMP04 | Password: IT04@123 | Role: IT Executive

PROCUREMENT DEPARTMENT:
20. Username: PROC_MANAGER | Password: PRM@123 | Role: Procurement Manager
21. Username: PROC_EMP01 | Password: PR01@123 | Role: Procurement Executive
22. Username: PROC_EMP02 | Password: PR02@123 | Role: Procurement Executive
23. Username: PROC_EMP03 | Password: PR03@123 | Role: Procurement Executive
24. Username: PROC_EMP04 | Password: PR04@123 | Role: Procurement Executive

SALES DEPARTMENT:
25. Username: SALES_MANAGER | Password: SLM@123 | Role: Sales Manager
26. Username: SALES_EMP01 | Password: SL01@123 | Role: Sales Executive
27. Username: SALES_EMP02 | Password: SL02@123 | Role: Sales Executive
28. Username: SALES_EMP03 | Password: SL03@123 | Role: Sales Executive
29. Username: SALES_EMP04 | Password: SL04@123 | Role: Sales Executive

WAREHOUSE DEPARTMENT:
30. Username: WH_MANAGER | Password: WHM@123 | Role: Warehouse Manager
31. Username: WH_COORD | Password: WHC@123 | Role: Warehouse Coordinator
32. Username: WH_EMP02 | Password: WH02@123 | Role: Warehouse Executive
33. Username: WH_EMP03 | Password: WH03@123 | Role: Warehouse Executive
34. Username: WH_EMP04 | Password: WH04@123 | Role: Warehouse Executive
35. Username: WH_EMP05 | Password: WH05@123 | Role: Warehouse Executive
36. Username: WH_EMP06 | Password: WH06@123 | Role: Warehouse Executive

LOGISTICS DEPARTMENT:
37. Username: LOG_MANAGER | Password: LOGM@123 | Role: Logistics Manager
38. Username: LOG_EMP01 | Password: LOG01@123 | Role: Logistics Executive
39. Username: LOG_EMP02 | Password: LOG02@123 | Role: Logistics Executive
40. Username: LOG_EMP03 | Password: LOG03@123 | Role: Logistics Executive
41. Username: LOG_EMP04 | Password: LOG04@123 | Role: Logistics Executive

TRANSPORT DEPARTMENT:
42. Username: TRANS_MANAGER | Password: TRM@123 | Role: Transport Manager
43. Username: TRANS_COORD | Password: TRC@123 | Role: Transport Coordinator
44. Username: TRANS_EMP02 | Password: TR02@123 | Role: Transport Executive
45. Username: TRANS_EMP03 | Password: TR03@123 | Role: Transport Executive
46. Username: TRANS_EMP04 | Password: TR04@123 | Role: Transport Executive

Total: 43 user accounts
```

### 6.2 Assign User Permissions

```
For each user:
1. Click on username
2. Go to "Permissions" tab
3. Assign modules:
   - Module access
   - Department access
   - Report access
   - Document type access
4. Click "Save"
```

### 6.3 Force Password Change on First Login

```
1. Go to: Settings → Security → Password Policy
2. Enable: "Change Password on First Login"
3. Set Password Expiry: 90 days
4. Set Minimum Password Length: 8 characters
5. Require: Uppercase, Lowercase, Numbers, Special Characters
6. Click "Apply"
```

---

## Step 7: Start OXO ERP

### 7.1 Launch TallyPrime with OXO ERP

```
1. Double-click TallyPrime icon
2. At Tally Gateway, select company: "ACE LOGISTIC"
3. Click "Open"
4. You will see the OXO ERP Gateway screen with branding:

    ====================================================
                    OXO ERP
        Enterprise Resource Planning System
                  ACE LOGISTIC
           Smart • Secure • Reliable
                   Version 1.0
    ====================================================

5. Login screen appears:
   "OXO ERP LOGIN – ACE LOGISTIC"
6. Enter username and password
7. On first login, system will prompt to change password
8. After password change, OXO ERP Dashboard loads
```

### 7.2 Select Your Theme

```
1. After login, go to: Settings → Themes
2. Choose your preferred theme:
   ✓ Executive Dark
   ✓ Corporate Blue
   ✓ Corporate Light
   ✓ Finance Green
   ✓ HR Purple
   ✓ Sales Red
   ✓ Procurement Orange
   ✓ Warehouse Brown
   ✓ Logistics Navy
   ✓ Transport Grey
   ✓ IT Black
   ✓ Classic Tally
   ✓ Modern ERP
   ✓ Midnight Blue
   ✓ Premium Gold
3. Click "Apply & Save"
4. Theme changes immediately
```

### 7.3 Configure Company Profile

```
1. Go to: Company Profile
2. Only HR_MANAGER can edit. Others see read-only.
3. Add Company Logo:
   - Settings → Company Profile → Upload Logo
   - Logo file: .jpg or .png (max 2 MB)
4. Add Company Stamp:
   - Settings → Company Profile → Upload Stamp
   - Stamp file: .jpg or .png (max 2 MB)
5. Add Digital Signature:
   - Settings → Company Profile → Upload Signature
   - Signature file: .jpg or .png (max 1 MB)
6. Click "Save"
```

### 7.4 Access Different Modules

```
Main Menu:
├── Dashboard (Role-based)
├── HR Department
│   ├── Employee Master
│   ├── Attendance
│   ├── Leave Management
│   ├── Payroll
│   └── HR Reports
├── Accounts Department
│   ├── Ledgers
│   ├── Vouchers
│   ├── GST Management
│   ├── Banking
│   └── Financial Reports
├── Procurement Department
│   ├── Vendor Master
│   ├── Purchase Orders
│   └── Purchase Invoices
├── Sales Department
│   ├── Customer Master
│   ├── Quotations
│   ├── Sales Orders
│   └── Sales Invoices
├── Warehouse Department
│   ├── Inventory
│   ├── Stock Transfer
│   ├── GRN
│   └── Stock Verification
├── Logistics Department
│   ├── Shipment Management
│   ├── Dispatch
│   └── Import/Export Docs
├── Transport Department
│   ├── Vehicle Master
│   ├── Driver Master
│   ├── Trip Planning
│   └── Fuel Management
├── Documents → Track document workflow
├── Reports → All analytical reports
├── Approvals → Pending approvals
├── Audit Log → Complete audit trail
├── User Management → Create/manage users
├── Settings → Configure system
└── Backup & Restore → Database backup
```

---

## Troubleshooting

### Issue 1: TallyPrime Installation Fails

**Symptom**: Installation hangs or shows error

**Solution**:
```
1. Uninstall TallyPrime completely:
   - Control Panel → Programs → Uninstall
   - Delete folder: C:\Program Files\Tally Solutions\TallyPrime
2. Restart PC
3. Clear temp files:
   - Press Win + R
   - Type: %temp%
   - Delete all files
4. Re-download TallyPrime installer
5. Run as Administrator
6. Install to C:\Tally\TallyPrime instead
```

### Issue 2: OXO ERP Gateway Not Showing

**Symptom**: TallyPrime opens but no OXO ERP branding

**Solution**:
```
1. Verify TDL files are in correct folder
2. TallyPrime TDL folder path:
   C:\Program Files\Tally Solutions\TallyPrime\TDL\
3. Restart TallyPrime (completely close and reopen)
4. If still not showing, copy TDL files again
5. The system compiles TDL on startup (5-10 seconds)
```

### Issue 3: Cannot Login with User Credentials

**Symptom**: Login fails with "Invalid Username or Password"

**Solution**:
```
1. Check username spelling (case-sensitive)
2. Verify password is correct:
   - CEO / CEO@123
   - Check for caps lock
3. Reset password:
   - Login as CEO
   - Go to: User Management → Select User
   - Click "Reset Password"
   - Set new password and inform user
4. Check if user is enabled:
   - User Management → Select User
   - Verify "Status" = Enabled
```

### Issue 4: Company Database Not Found

**Symptom**: Cannot open ACE LOGISTIC company

**Solution**:
```
1. Verify company exists:
   - Go to: Gateway → Open Company
   - Look for "ACE LOGISTIC"
2. If not listed:
   - Click "Create Company" (Step 4)
   - Create new company with same name
3. If database corrupted:
   - Restore from backup
   - OR recreate company and import data
```

### Issue 5: TDL Compilation Error

**Symptom**: TallyPrime shows "TDL Compilation Error"

**Solution**:
```
1. Check TDL file syntax
2. Verify all TDL files are in TDL folder
3. Remove corrupted .tdl file
4. Restart TallyPrime
5. Check log file:
   C:\Program Files\Tally Solutions\TallyPrime\Log\
   Look for TDL compilation errors
6. Compare syntax with working TDL files
```

### Issue 6: Slow Performance

**Symptom**: OXO ERP runs slowly

**Solution**:
```
1. Check system resources:
   - Task Manager → Performance
   - Ensure RAM usage < 80%
   - CPU usage < 60%
2. Disable unnecessary programs
3. Increase virtual memory:
   - Right-click "This PC" → Properties
   - Advanced system settings
   - Performance → Advanced
   - Virtual memory → Increase to 16 GB
4. Update network drivers
5. Defragment hard disk (if HDD, not SSD)
```

### Issue 7: Cannot Upload Company Logo

**Symptom**: Logo upload fails

**Solution**:
```
1. Check file format:
   - Only .jpg or .png allowed
   - Max size: 2 MB
2. Resize image if too large:
   - Use Paint or online tool
   - Recommended: 400x400 pixels
3. Save as .jpg with low compression
4. Ensure user is HR_MANAGER
5. Check folder permissions:
   - C:\Tally\OXO-ERP\MEDIA\
   - Verify write permissions
```

### Issue 8: Document Numbering Not Working

**Symptom**: Documents not getting automatic numbers

**Solution**:
```
1. Go to: Settings → Document Numbering
2. Verify format:
   HR-2026-000001
   ACC-2026-000001
   (etc.)
3. Check counters are initialized
4. Click "Reset Counters" and "Reinitialize"
5. Create test document to verify numbering
```

### Issue 9: Approval Workflow Stuck

**Symptom**: Document stuck at approval stage

**Solution**:
```
1. Check approver's user status (enabled/disabled)
2. Verify approver has permission for that module
3. Check document department matches approver's department
4. Escalate to higher authority:
   - Go to: Documents → Stuck Document
   - Click "Escalate"
   - Route to CEO for approval
5. If CEO approves, document moves forward
```

### Issue 10: Backup Failed

**Symptom**: Automatic backup not running

**Solution**:
```
1. Check backup folder exists:
   C:\Tally\BACKUPS\
2. Verify write permissions
3. Check available disk space (need 50 GB free)
4. Manual backup:
   - Settings → Backup & Restore
   - Click "Manual Backup Now"
5. Verify backup completed:
   - Backup folder should have .zip file
   - With today's date in filename
```

---

## Quick Reference: First Login

### Test Login - Try the CEO Account

```
Username: CEO
Password: CEO@123

Steps:
1. Open TallyPrime
2. Select company: ACE LOGISTIC
3. Click Open
4. You see OXO ERP login screen
5. Enter: CEO | CEO@123
6. Click Login
7. System asks to change password (first login)
8. Enter new password (min 8 characters, mixed case, numbers)
9. Confirm new password
10. Click Change Password
11. Dashboard loads - You're in! ✓
```

---

## Support & Help

- **Documentation**: Check DOCUMENTATION/ folder
- **TDL Issues**: See DOCUMENTATION/TDL-DEVELOPMENT.md
- **Workflow Help**: See DOCUMENTATION/WORKFLOW-SETUP.md
- **Error Messages**: See DOCUMENTATION/TROUBLESHOOTING.md

---

## Next Steps After Installation

1. ✅ Create company database
2. ✅ Import master data (departments, roles)
3. ✅ Create all user accounts (43 users)
4. ✅ Test login with CEO account
5. ✅ Configure company profile
6. ✅ Upload logo, stamp, signature
7. ✅ Create ledgers and ledger groups
8. ✅ Create customer and vendor masters
9. ✅ Create product/item masters
10. ✅ Configure backup automation
11. ✅ Create test purchase order
12. ✅ Test approval workflow
13. ✅ Test document posting
14. ✅ Generate first report
15. ✅ Create daily backup

---

## Estimated Time to Complete Setup

| Step | Time |
|------|------|
| Install TallyPrime | 10-15 min |
| Extract OXO ERP files | 2-3 min |
| Copy TDL files | 2 min |
| Create company | 5-10 min |
| Import master data | 10-15 min |
| Create 43 user accounts | 20-30 min |
| Configure company profile | 5-10 min |
| Test login & setup themes | 5-10 min |
| **TOTAL** | **60-90 minutes** |

---

## Installation Complete! 🎉

Once you complete all steps above, OXO ERP is ready to use.

**Default Gateway Branding:**
```
====================================================
                    OXO ERP
        Enterprise Resource Planning System
                  ACE LOGISTIC
           Smart • Secure • Reliable
                   Version 1.0
====================================================
```

**Powered By OXO ERP | Developed for ACE LOGISTIC**

---

## Common First-Time Questions

**Q: Can I run OXO ERP without TallyPrime?**
A: No. OXO ERP is built as TDL extension for TallyPrime/Tally ERP 9.

**Q: Can I use it on Mac?**
A: No. Requires Windows 10 Pro or Windows Server 2016+.

**Q: Can I run it online/cloud?**
A: Yes, with Windows Server in cloud environment.

**Q: Do I need SQL Server?**
A: No. TallyPrime includes built-in database. SQL Server is optional for advanced reporting.

**Q: Can I export data to Excel?**
A: Yes. All reports support export to Excel, PDF, and CSV.

**Q: How do I create backups?**
A: Automatic daily backups run at 2 AM. Manual backups: Settings → Backup & Restore.

**Q: What if I forget admin password?**
A: Restore from backup OR reinstall company database.

---

**Last Updated**: 2026-01-01  
**Version**: 1.0  
**Status**: Production Ready ✓
