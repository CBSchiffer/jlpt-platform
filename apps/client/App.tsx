import { StyleSheet, Text, View } from "react-native";

export default function App() {
  return (
    <View style={styles.page}>
      <View style={styles.content}>
        <Text style={styles.label}>JLPT Platform</Text>
        <Text accessibilityRole="header" style={styles.title}>
          日本語の読解練習
        </Text>
        <Text style={styles.note}>Japanese reading practice</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  page: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
    backgroundColor: "#faf8f2",
    padding: 24,
  },
  content: {
    borderLeftColor: "#ae402d",
    borderLeftWidth: 4,
    paddingLeft: 20,
    gap: 12,
  },
  label: {
    color: "#94301e",
    fontSize: 15,
    fontWeight: "600",
    letterSpacing: 1,
  },
  title: { color: "#192b34", fontSize: 32, fontWeight: "700" },
  note: { color: "#48585d", fontSize: 18 },
});
