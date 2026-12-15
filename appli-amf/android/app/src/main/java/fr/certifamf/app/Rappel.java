package fr.certifamf.app;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;

import java.util.Calendar;

/** Rappel quotidien de révision (alarme inexacte, sans permission spéciale). */
final class Rappel {
    private Rappel() {}

    static void enregistrer(Context c, boolean actif, int heure, int minute) {
        c.getSharedPreferences("rappel", Context.MODE_PRIVATE).edit()
                .putBoolean("actif", actif).putInt("heure", heure).putInt("minute", minute).apply();
        programmer(c);
    }

    static void programmer(Context c) {
        SharedPreferences p = c.getSharedPreferences("rappel", Context.MODE_PRIVATE);
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        PendingIntent pi = PendingIntent.getBroadcast(c, 0, new Intent(c, ReminderReceiver.class),
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        am.cancel(pi);
        if (!p.getBoolean("actif", false)) return;
        Calendar cal = Calendar.getInstance();
        cal.set(Calendar.HOUR_OF_DAY, p.getInt("heure", 19));
        cal.set(Calendar.MINUTE, p.getInt("minute", 0));
        cal.set(Calendar.SECOND, 0);
        if (cal.getTimeInMillis() <= System.currentTimeMillis()) cal.add(Calendar.DAY_OF_MONTH, 1);
        am.setInexactRepeating(AlarmManager.RTC_WAKEUP, cal.getTimeInMillis(), AlarmManager.INTERVAL_DAY, pi);
    }
}
