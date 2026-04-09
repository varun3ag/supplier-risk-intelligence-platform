function analyzeSuppliers() {
  try {
    var pythonUrl = 'https://workv1.pythonanywhere.com/analyze';
    var response = UrlFetchApp.fetch(pythonUrl);
    var data = JSON.parse(response.getContentText());
    
    var sheet = SpreadsheetApp.getActiveSheet();
    
    // Clear old data (keep header)
    var lastRow = sheet.getLastRow();
    if (lastRow > 1) {
      sheet.deleteRows(2, lastRow - 1);
    }
    
    // Add new data from Python
    for (var i = 0; i < data.results.length; i++) {
      var s = data.results[i];
      
      sheet.appendRow([
        new Date(s.timestamp).toLocaleString(),
        s.supplier,
        s.region,
        s.on_time,
        s.defect,
        s.cost,
        s.late_days,
        s.risk_level,
        s.risk_score,
        s.ai_insight
      ]);
    }
    
    // Send alert if critical suppliers found
    if (data.critical_count > 0) {
      sendCriticalAlert(data.alerts, data.critical_count);
    }
    
    Logger.log('SUCCESS: ' + data.total_suppliers + ' suppliers analyzed. Critical: ' + data.critical_count);
    
  } catch (error) {
    Logger.log('ERROR: ' + error);
    sendErrorNotification(error);
  }
}

function sendCriticalAlert(alerts, criticalCount) {
  var emailBody = '🚨 CRITICAL SUPPLIERS ALERT!\n\n';
  emailBody += 'Date: ' + new Date() + '\n';
  emailBody += 'Critical Count: ' + criticalCount + '\n\n';
  emailBody += '=== CRITICAL SUPPLIERS ===\n\n';
  
  for (var i = 0; i < alerts.length; i++) {
    var alert = alerts[i];
    emailBody += (i + 1) + '. ' + alert.supplier + ' (' + alert.region + ')\n';
    emailBody += '   Risk Level: ' + alert.risk_level + '\n';
    emailBody += '   Risk Score: ' + alert.risk_score + '/100\n';
    emailBody += '   On-Time: ' + alert.on_time + '%\n';
    emailBody += '   Defect Rate: ' + alert.defect + '%\n';
    emailBody += '   AI Insight: ' + alert.ai_insight + '\n\n';
  }
  
  emailBody += '\n=== ACTION REQUIRED ===\n';
  emailBody += 'Review and take action on critical suppliers immediately.\n';
  emailBody += 'Check the dashboard for full details.';
  
  GmailApp.sendEmail(
    Session.getActiveUser().getEmail(),
    '⚠️ CRITICAL SUPPLIERS DETECTED',
    emailBody
  );
}

function sendErrorNotification(error) {
  var emailBody = '❌ ERROR in Supplier Risk Analysis\n\n';
  emailBody += 'Error Details: ' + error + '\n\n';
  emailBody += 'Time: ' + new Date() + '\n';
  emailBody += 'Please check:\n';
  emailBody += '1. Python API is running\n';
  emailBody += '2. Google Sheets is accessible\n';
  emailBody += '3. OpenAI API key is valid\n';
  
  GmailApp.sendEmail(
    Session.getActiveUser().getEmail(),
    '❌ SUPPLIER ANALYSIS ERROR',
    emailBody
  );
}

function testManually() {
  analyzeSuppliers();
}