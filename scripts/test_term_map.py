import unittest

from scripts.term_map import TERM_MAP, main


class TestTermMap(unittest.TestCase):
    def test_longest_match_first(self) -> None:
        result = main("盤頂淨口漏油，換偈油同偈油隔")["processed_query"]
        self.assertIn("cylinder head gasket", result)
        self.assertIn("engine oil", result)
        self.assertIn("oil filter", result)
        self.assertNotIn("cylinder head ", result.replace("cylinder head gasket", ""))

    def test_fixed_entries(self) -> None:
        self.assertEqual(TERM_MAP["油缸"], "fuel tank")
        self.assertEqual(TERM_MAP["偈油隔"], "oil filter")
        self.assertEqual(TERM_MAP["吸必打"], "carburetor")
        self.assertEqual(TERM_MAP["盤頂淨口"], "cylinder head gasket")

    def test_fuel_tank_and_tools(self) -> None:
        result = main("拆油缸要用幾大扑頭同磅尺？")["processed_query"]
        self.assertIn("fuel tank", result)
        self.assertIn("socket", result)
        self.assertIn("torque wrench", result)

    def test_piston_variants(self) -> None:
        self.assertIn("piston rings", main("換遮呤")["processed_query"])
        self.assertIn("piston seizure", main("乸遮")["processed_query"])
        self.assertIn("piston", main("洗遮")["processed_query"])

    def test_no_match_passthrough(self) -> None:
        query = "CB400 Revo idle rpm spec?"
        self.assertEqual(main(query)["processed_query"], query)


if __name__ == "__main__":
    unittest.main()
